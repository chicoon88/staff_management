-- Applied to 88 Commerce Supabase on 2026-12-09.
-- Private Storage bucket 'commerce-installers' must exist, non-public and admin-only.
-- This migration stores metadata only, not ZIP bytes.
create table if not exists public.commerce_installer_releases (
 id bigint generated always as identity primary key,
 store_id bigint not null default 3 check(store_id=3),
 prepare_version text not null check(prepare_version ~ '^[0-9]+[.][0-9]+[.][0-9]+$'),
 shipping_version text not null check(shipping_version ~ '^[0-9]+[.][0-9]+[.][0-9]+$'),
 storage_path text not null unique check(storage_path ~ '^store_3/88_COMMERCE_UNIFIED_PREPARE[0-9]+_SHIPPING[0-9]+[.]zip$'),
 sha256 text not null check(sha256 ~ '^[a-f0-9]{64}$'),
 file_size bigint not null check(file_size between 1000 and 52428800),
 published_at timestamptz not null default now(),
 published_by uuid default auth.uid(),
 unique(store_id,prepare_version,shipping_version)
);
alter table public.commerce_installer_releases enable row level security;
revoke all on public.commerce_installer_releases from anon, authenticated;
grant select on public.commerce_installer_releases to authenticated;
drop policy if exists commerce_installer_releases_read on public.commerce_installer_releases;
create policy commerce_installer_releases_read on public.commerce_installer_releases
for select to authenticated using (auth.uid() is not null and public.app_is_admin() and store_id=3);
create or replace function public.commerce_installer_publish(
 p_prepare_version text,p_shipping_version text,p_file_name text,p_sha256 text,p_file_size bigint
) returns jsonb language plpgsql security definer set search_path=public,pg_temp as $$
declare v_id bigint;v_path text;v_current record;
begin
 if auth.uid() is null or not public.app_is_admin() then
  raise exception '최고관리자 권한이 필요합니다' using errcode='42501';end if;
 if p_prepare_version !~ '^[0-9]+[.][0-9]+[.][0-9]+$' or p_shipping_version !~ '^[0-9]+[.][0-9]+[.][0-9]+$' then
  raise exception '버전 형식 오류';end if;
 if p_sha256 !~ '^[a-f0-9]{64}$' or p_file_size not between 1000 and 52428800 then
  raise exception '파일 검증 정보가 올바르지 않습니다';end if;
 if p_file_name !~ '^88_COMMERCE_UNIFIED_PREPARE[0-9]+_SHIPPING[0-9]+[.]zip$' then
  raise exception '통합 설치 ZIP만 정식 발행할 수 있습니다';end if;
 v_path:='store_3/'||p_file_name;
 if not exists(select 1 from storage.objects o where o.bucket_id='commerce-installers' and o.name=v_path) then
  raise exception '스토리지에 파일이 업로드되지 않았습니다';end if;
 select id,sha256 into v_current from public.commerce_installer_releases where storage_path=v_path for update;
 if found then
  if v_current.sha256 <> p_sha256 then raise exception '동일 파일명/체크섬 충돌';end if;
  return jsonb_build_object('ok',true,'id',v_current.id,'already_exists',true);
 end if;
 insert into public.commerce_installer_releases(store_id,prepare_version,shipping_version,storage_path,sha256,file_size,published_by)
 values(3,p_prepare_version,p_shipping_version,v_path,p_sha256,p_file_size,auth.uid()) returning id into v_id;
 return jsonb_build_object('ok',true,'id',v_id,'already_exists',false);
end $$;
revoke all on function public.commerce_installer_publish(text,text,text,text,bigint) from public,anon;
grant execute on function public.commerce_installer_publish(text,text,text,text,bigint) to authenticated;
