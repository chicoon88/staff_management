# 88커머스 작업/인수인계 로그

본 파일은 Codex 작업 후 **실제 한 작업만** 간결히 추가한다. 말로만 완료하거나 동작 확인 없는 기능을 성공 처리하지 않는다. 새 채팅에서는 최신 항목부터 읽는다.

## 2026-12-09 — 사용자 지시에 따른 정상 버전 롤백
- 사용자 지시: 정상 작동했던 **PREPARE V0.90.29 / SHIPPING V0.46.3**으로 복원하고, 그 이후 요청/구현 시도는 전부 버릴 것.
- GitHub: `index.html`을 원클릭 업데이트 코드 4건 이전 상태로 되돌림.
- 기록 커밋: `c17329fb50e5ed313c9b56a13cd675e3f72edb11`.
- Supabase: `commerce_installer_releases`에서 V0.90.30 (ID 8), V0.90.31 (ID 9) 발행 등록 제거. 승인 V0.90.29 (ID 7)을 서버 최신으로 유지.
- 패키지: `store_3/88_COMMERCE_UNIFIED_PREPARE09029_SHIPPING0463.zip`; 서버 payload 실제 파일 길이와 SHA-256 일치 확인.
- 유지: 과거 ZIP payload와 기존 주문/재고/송장 데이터는 삭제하지 않음.
- **검증된 것**: GitHub 코드 롤백, 서버 최신 릴리스 행, 실제 ZIP 바이트 해시 및 길이.
- **검증하지 못한 것**: 각 Windows PC에 설치된 PREPARE/SHIPPING 버전, 재설치 작업, 현장 자동화 end-to-end 실행, 프린터/Native Messaging 실동작.
- 다음에 사용자 새 요청이 없으면 기능 변경 금지. Codex 이전 준비(영구 프로젝트 문서)를 별도 기록.

## 2026-12-09 — Codex 이전을 위한 프로젝트 기준 문서 도입
- `AGENTS.md` 및 `docs/88_COMMERCE_CONTEXT.md`를 신규 작성하여 채팅 길이/세션과 무관하게 Codex에서 참조할 수 있도록 함.
- 미완료/취소된 후속 기능을 현재 개발 백로그로 재등록하지 않음.
- 이 문서 추가는 운영 애플리케이션 기능 변경이 아님.

## 2026-12-09 — 클라우드 기준본 및 설치본 접근 조사
- 범위: PREPARE V0.90.29 / SHIPPING V0.46.3 기준으로 저장소와 운영 설치본을 읽기 전용 조사. 이후 요청은 취소 상태.
- 조사 커밋: GitHub `main`과 체크아웃 `7ca0ebfe0c1233097b9ac4d6fff343aaf41a7550` 일치. `git hash-object index.html`은 롤백 기준 blob `39c96c85c032cca2a8c2bad1c06672af9f5dd247`과 일치.
- 코드 구조: 단일 HTML 대시보드, ZIP 발행용 Python 스크립트/GitHub Actions, 릴리스 카탈로그 SQL. 체크아웃에 승인 ZIP, PREPARE/SHIPPING 확장 원본 및 Native Messaging 파일 없음.
- 검사: Python `ast.parse` 통과. 대시보드 인라인 JS 32개 `node --check` 통과. 승인 버전 문자열과 매니페스트를 담은 합성 ZIP에서 Python `verify()` 실패(`Installer version mismatch: script=[]`). 버전 정규식에 중복 이스케이프가 있으며, 실제 승인 ZIP에 대한 검사 결과는 없음.
- 서버: `curl` Supabase REST 연결이 클라우드 프록시 CONNECT 403으로 차단. 현재 release ID 7 및 ZIP 바이트 재확인 미실시. Supabase 호스트 허용과 재사용 작업 지침을 환경 설정 초안에 저장.
- 배포·운영 데이터: 배포·설치 실행·운영 데이터 변경 없음. 승인 원본 ZIP 또는 승인된 읽기 접근이 확보되면 등록 정보와 ZIP 크기·SHA-256·내부 구성을 대조할 수 있음.
- 현장 Windows/Chrome/Native Messaging/프린터 및 Cafe24·로젠 end-to-end 미검증.

## 이후 작업 기록 템플릿
### YYYY-MM-DD — 작업명
- 사용자 승인 요청/범위:
- 수정 파일/커밋:
- 코드·자동테스트 결과:
- 서버 배포 결과:
- 현장 Windows/Chrome/프린터 실검증:
- 운영 데이터 영향:
- 미완료/다음 작업:
