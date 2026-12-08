-- 88 Commerce PC handoff removal (2026-12-09)
-- Server migration already applied to Supabase project gxdimhvslurvniwughrs.
-- Allow acquire from any PC. Per-write lease token, revision compare, and immutable order/shipping records are retained.
create or replace function public.commerce_auto_bridge_acquire(p_device text)
returns jsonb language plpgsql security definer set search_path to 'public', 'pg_temp'
as $function$
declare x public.commerce_auto_shared_state%rowtype; v_lease uuid;
begin
 if auth.uid() is null or not public.app_is_admin() then raise exception '관리자만 실행할 수 있습니다' using errcode='42501'; end if;
 if p_device is null or p_device !~ '^[0-9a-f-]{36}$' then raise exception 'PC 식별값 오류'; end if;
 insert into public.commerce_auto_shared_state(store_id) values(3) on conflict(store_id) do nothing;
 select * into x from public.commerce_auto_shared_state where store_id=3 for update;
 if x.snapshot is null then return jsonb_build_object('state','need_seed','revision',0); end if;
 v_lease=case when x.lease_expires_at>now() and x.owner_device=p_device then x.lease_id else gen_random_uuid() end;
 update public.commerce_auto_shared_state set owner_device=p_device,lease_id=v_lease,
 lease_expires_at=now()+interval '120 seconds' where store_id=3;
 return jsonb_build_object('state','ok','revision',x.revision,'lease_id',v_lease,'snapshot',x.snapshot);
end $function$;

create or replace function public.commerce_auto_bridge_status()
returns jsonb language plpgsql stable security definer set search_path to 'public', 'pg_temp'
as $function$
declare x public.commerce_auto_shared_state%rowtype;
begin
 if auth.uid() is null or not public.app_is_admin() then raise exception '관리자만 사용할 수 있습니다' using errcode='42501';end if;
 select * into x from public.commerce_auto_shared_state where store_id=3;
 return jsonb_build_object('initialized',x.snapshot is not null,'revision',coalesce(x.revision,0),
 'busy',false,'owner_device',null,'updated_at',x.updated_at,'expires_at',null,
 'rules',(select count(*) from jsonb_object_keys(coalesce(x.snapshot->'packRules','{}'::jsonb))));
end $function$;