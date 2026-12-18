# 88 프로젝트 — 첨부 없이 이어서 작업하기

새 채팅 첫 지시: **chicoon88/staff_management의 서버 기준 인수인계로 이어서 작업해. [이번 요청]**

## 시작 순서
1. GitHub에서 `main`의 `AGENTS.md`, `docs/88_COMMERCE_CONTEXT.md`, `docs/88_COMMERCE_WORKLOG.md`와 이번 작업의 대상 파일을 읽는다.
2. 승인된 Supabase 연결에서 프로젝트 `gxdimhvslurvniwughrs`, `store_id=3`의 `commerce_project_master`와 최신 `commerce_project_journal`을 조회한다. 이 값은 88 프로젝트 문서/배포 레지스트리의 범위다. 약국별 운영 권한이나 업장 범위를 변경하는 값으로 사용하지 않는다.
3. 아래 조회로 최신 설치본을 확인한다. 대시보드 작업은 GitHub의 실제 소스 및 운영 배포 버전도 별도 확인한다.
4. 수정 대상이 PREPARE/SHIPPING이면 최신 발행 ZIP을 에이전트가 비공개 서버에서 작업공간으로 가져와 검증하고 푼다. 문서나 대시보드만 수정할 때는 ZIP을 받지 않아도 된다. 과거 작업의 ZIP은 명시된 롤백 또는 비교에만 사용한다.
5. 검증 및 배포 결과를 서버 프로젝트 기록과 GitHub 작업기록에 남긴다.

```sql
SELECT id, prepare_version, shipping_version, release_revision, storage_path, sha256, file_size
FROM public.commerce_installer_releases WHERE store_id=3
ORDER BY string_to_array(prepare_version,'.')::int[] DESC,
         string_to_array(shipping_version,'.')::int[] DESC, release_revision DESC, id DESC LIMIT 1;

SELECT document_key,title,revision,body FROM public.commerce_project_master WHERE store_id=3 ORDER BY document_key;
SELECT id,title,body,status,related_version,created_at
FROM public.commerce_project_journal WHERE store_id=3 ORDER BY id DESC LIMIT 20;
```

## Windows/Chrome 설치 ZIP 확보
권한 있는 파일 다운로드가 가능하면 해당 버전의 서버 파일을 직접 받는다. SQL 커넥터만 가능하면 레지스트리가 반환한 `storage_path`에 정확히 일치하는 `commerce_installer_payloads.zip_base64`를 순서대로 최대 12000자씩 읽어 작업공간 파일로 결합한다. 첫 위치는 1, 다음 위치는 12001이다. 처음에 `length(zip_base64)`를 확인하고 각 응답 길이와 순서를 검사한다. 결과가 잘리면 더 작은 조각으로 읽는다. Base64 디코딩 후 레지스트리의 파일 크기와 SHA-256을 비교하고 ZIP CRC 및 manifest를 확인한다. 설치본과 Base64는 사용자 메시지나 공개 저장소에 출력하거나 올리지 않는다. 임시 파일을 만들 권한이나 커넥터 접근이 없으면 정확한 차단 원인을 알리고 승인된 접근을 요청한다.

## 새 환경에 연결이 없을 때
ChatGPT/Codex는 승인된 GitHub 및 Supabase 연결을 선택한다. Claude/Claude Code에도 같은 저장소와 Supabase 프로젝트를 연결한다. 읽기 시작 시 프로젝트 범위 읽기 전용 연결을 우선 사용하며 변경은 권한 있는 연결을 사용한다. 연결 권한은 환경마다 다를 수 있으므로 실제 읽기를 한 번 수행해 확인한다. 채팅에 토큰이나 비밀번호 입력을 요청하지 않는다.

기존 통합 설치 ZIP은 실제 PC 설치용이며 인수인계 ZIP은 백업·오프라인용이다. 새 채팅에 두 파일을 매번 첨부하는 절차는 폐지한다.
