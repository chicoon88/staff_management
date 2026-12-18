# 최신 배포: 2026-12-12 PREPARE V0.90.29 R18 / SHIPPING V0.46.3 R18

## 2026-12-12 — R18 인쇄 미리보기·단계 전환 및 PREPARE 직접 실행
- 사용자 R17 PREPARE 실제 화면 확인. 미리보기 좌측 지시서 대비 창 과대, 버튼은 지시서 바로 아래 배치 요청. 자동화 중 대시보드 버튼으로 이미 열려 있는 PREPARE 탭 또는 Cafe24 탭 활성화 시 갑자기 진행되는 체감 보고. PREPARE 자체 전체 자동 실행도 가능해야 하며 기존 대시보드 전체/추가 자동 실행 유지 요청.
- 서버 rev322(21:20:42 KST) 기록: cafe 21:13:45.667~21:14:11.414, download 21:15:01.054~21:15:01.454, requestExport 21:15:25.097~21:15:26.506, newExport 21:15:26.516~21:15:44.321, logen 21:19:19.078~21:19:39.511, audit 15.8초, upload 2.4초, send 2.6초. cafe→download 약50초, download→requestExport 약24초 간격 확인. 브라우저 스케줄링/서버/사용자 개입별 정확한 원인 구분 미확정.
- R18 panel.html 미리보기 width min(190mm+54px,96vw), 실제 A4 콘텐츠 폭에 맞춤, 높이 제한/세로 스크롤, 3버튼 중앙에 문서 바로 아래. 기존 iframe srcdoc, 출력 HTML, 승인/수정/취소 의미 그대로. panel.js 인쇄 단계 실제 PREPARE 탭 포커스 복귀, XLSX 저장 완료는 downloads.onChanged 및 최초 즉시 조회, 45초 timeout/실패 처리. 기존 중복 1.5초 대기 제거(⑤ 기존 팝업 실제 로딩 확인 유지). background.js 명시적 runStep 완료 시 요청한 정확한 PREPARE tabId 활성화 후 응답, Cafe24 다운로드/인쇄 전 활성화 순서 변경, 단계 기록 finishedAt/replyAt/panelReturn 추가. 자동 추적은 포커스 변경 대상 아님. 실제 지연 개선 현장 확인 필요.
- PREPARE 직접 전체/추가 실행 버튼 runDirectR18: 기존 유효 인증 세션 재사용; 인증 없거나 실패 시 5분 만료 nonce+원래 panelId 기록 후 정확한 dashboard HTTPS URL의 prepConnectR18 인증 경로 열기, 현재 최고관리자+자동 인식된 PREPARE ID 일치 확인, 확장 external handler에서 origin/nonce/expiry/URL/id/원래 panel 및 서버 commerce_auto_bridge_status 관리자 검증. 기존 session 저장만, 새 권한/비밀번호/영구 토큰 저장 없음. 완료 후 원래 탭 복귀, 기존 sharedBoot/runAll gate. 로그인 만료 시 정상 로그인 필요. Dashboard launch 기존 PREPARE 먼저 활성화 후 실행 요청, 중복 explicit wake 제거, 부트 중이면 기다림. 기존 대시보드 버튼 유지. 같은 패널 직접/대시보드 중복 요청 차단. 자동화 중 추가 명령으로 인쇄·전송 재실행하지 않음. Dashboard index.html commit 0cf94eb38b525930984447c3e8a162b5ad632ac3 Vercel 성공.
- R17 직접 Downloads/동일 CMD 및 R16 updater 변경 없음. 기존 인쇄 문서/주문 대조/재고 계산/SHIPPING 업무/자동추적 그대로, 운영 데이터 변경 없음. 58개 전체 ZIP, 변경 8개(PREPARE background.js,panel.js,panel.html,shared_external.js, 양쪽 manifest,README,integrity), 50개 raw 동일. release ID26/revision18, 691071 bytes, SHA256 b869df7109d4c2be716fc0b0d15216be493339ae5625cd02a13630bf6a5442f8, journal ID55. R17 원본 보존.
- 검증: ZIP SHA/길이/central58, 8개 CRC, 6개 manifest/JS/HTML SHA, JS 구문 3개, 포커스 mock 2개, 다운로드 mock 4개, 인증·기존 실행 경로 정적 10개, Vercel success. 실제 Windows/Chrome 미리보기 화면, 자동화 전환 성능, nonce 인증 연결, R18 양쪽 자체 reload 미검증. 실제 주문 실행 중 재설치 금지. 다음 테스트는 설치 후 양쪽 R18 확인, PREPARE 직접 전체 실행 또는 대시보드 실행 중 하나씩 실제 주문 있는 날 사용, 동일 주문 재전송 금지.

---
# 최신 배포: 2026-12-12 PREPARE V0.90.29 R17 / SHIPPING V0.46.3 R17

## 2026-12-12 — R17 다운로드 직접 압축 해제 및 동일 CMD 반복 실행
- R16 현장: 최초 수동 Reload 이후 같은 CMD 재실행 시 FAILED: Package file hash mismatch: 88_PREPARE/native/host.json. 원본 ZIP SHA 및 원본 host.json SHA c5807c7357a96e10b854dac10aae51092d17d912d083ae17ecec7410213abd0f 정상. native/setup.ps1가 현재 PC 경로/ID에 맞게 설치 대상 host.json을 다시 작성하는 구조. 사용자는 기존부터 다운로드 폴더 바로 아래에 ZIP명으로 폴더 생성 없이 압축 해제해 왔으며 이 방식을 유지하도록 명시.
- R17 install.ps1: source root와 실제 Downloads 절대경로를 대소문자 무시 비교. DIRECT_DOWNLOADS인 경우만 mutable host.json을 원본 입력으로 소비하지 않고, 검증된 R16 원본 bytes를 내장한 base64 템플릿을 SHA256 검증 후 stage host.json으로 복원. 나머지 모든 원본 파일은 엄격한 해시 검증 유지. 별도 압축 폴더에서는 host.json도 기존대로 원본 해시 검사. stage 전체 검증 및 설치 직후 Native 설정 전 전체 검증 유지. 기존 setup.ps1로 PC별 host 재생성 후 name/type/path/allowed_origins/registry 검증. host.json만 설치 후 가변 파일로 처리. 다른 해시/보안 정책 변경 없음. 실제 다운로드 폴더에 바로 풀거나 하위 폴더에 풀기, 신규/기존/부분/동일 CMD 반복 설치 지원.
- 보고서 SOURCE_LAYOUT=DIRECT_DOWNLOADS 또는 SEPARATE_PACKAGE_FOLDER, NATIVE_TEMPLATE_USED, BACKUP_SCOPE 추가. 직접 풀기 시 CMD 이전에 이미 덮어쓴 예전 파일은 복원 불가하므로 AS_FOUND_AFTER_EXTRACTION 명시; Chrome 프로필/저장자료 그대로. R16 자체갱신 코드/업무/재고/포장/인쇄/주문/SHIPPING 로직 변경 없음. 양쪽 manifest version_name 및 PREPARE 화면 R17, integrity.release_revision=17. 설치 신호 기존 방식. 대시보드 R16+ 동적 리비전 확인 코드 유지, 신규 웹 배포 불필요. 운영 데이터 변경 없음.
- 독립 전체 ZIP 58개, R16 대비 6개 변경(양쪽 manifest, PREPARE panel.html, README, installer/install.ps1, integrity), 나머지 52개 raw ZIP record 원본 일치. release ID25/revision17, 683558 bytes, SHA256 331392daa55e0fb2e3aa8a4199d4ef7a69cabe87d24bbd76bcab6a9a681a8138, journal ID54. R16 원본 보존.
- 검증: ZIP SHA/크기/central58, 변경 CRC6, 3개 변경 manifest/panel SHA와 embedded host template SHA, 52개 raw 동일, 모델 시나리오 6개(동일경로 가변/누락 host 허용 후 복원, 다른 파일 불일치 거부, 별도경로 host 불일치 거부, 별도 정상, template 불일치 거부), installer 정적 13개. 실제 Windows PowerShell/Chrome 설치 및 자체 갱신 미검증. 사용자 기존 방식대로 Downloads에 바로 압축 해제하고 덮어쓰기 후 CMD, SOURCE LAYOUT 및 REQUEST_WRITTEN, 대시보드 실제 양쪽 R17 확인. 동일 CMD 재실행 테스트로 오류 재발/자체 갱신 검증. 이후 통합 배포도 이 직접 압축 해제 호환 유지.

---
# 최신 배포: 2026-12-12 PREPARE V0.90.29 R16 / SHIPPING V0.46.3 R16

## 2026-12-12 — R16 확장 자체 갱신으로 전환 (R14/R15 방식 폐기)
- R15 현장 CMD: 기존 ID 및 파일 설치 정상, PREPARE/SHIPPING 모두 EXACT_RELOAD_BUTTON_NOT_FOUND. UIA의 Chrome 버전/접근성 의존성으로 실패. R14 Chrome 전체 종료와 R15 UI Automation 모두 제거.
- R16: 양쪽 background.js 끝에 동일 독립 local installer reload protocol v1을 추가. 기존 업무 함수 수정 없음. 설치 후 무결성/Native 등록 확인 뒤 각 extension/88_update_request.json에 component, protocol, revision, versionName, 새 GUID nonce를 atomic File.Move/Replace로 기록. Installer revision은 integrity.release_revision에서 읽어 향후 자동 적용, 동일 버전 재설치도 새 nonce, 낮은 기존 리비전으로 다운그레이드 금지. 기존 백업/원자 교체/롤백/ID 보존 유지. Chrome 종료·UI 버튼 자동 클릭·새 권한·외부 명령 endpoint 없음.
- 자체 갱신: 30초 Chrome alarm, 시작/설치 이벤트에서 자기 package marker fetch(no-store), nonce 중복·이전 리비전 거부. 실제 manifest 일치/설치 이벤트 확인 상태와 reload 요청 상태 구분. 실행 중 PREPARE/SHIPPING/linked 예약/추적·열린 확장 작업 패널·공통 서버 미저장 차이 발견 시 보류. 사용자 업무 종료와 확장 작업 패널 닫기는 필요(일반 Chrome 탭 유지). 저장·업무 자동 실행 없음. 구버전 R15 이하 실행 중에는 자체 갱신 코드가 없으므로 최초 R16 정상 Reload 두 개 한 번 필요, 신규 PC 최초 Chrome Load unpacked 승인 필요. R16+ 이후 기존 CMD 설치 신호로 자체 갱신 목표. 공동 서버 세션은 확장 reload 후 명시적 재연결 필요할 수 있음.
- PREPARE shared_external.js ping에 SHIPPING versionName 및 PREPARE localReload health 추가. Dashboard index.html commit 8a960144d7734d520d9579a15a5cf710d8148bd8 Vercel 성공: R16+ 실제 양쪽 리비전 일치·활성 확인, 자체 갱신 상태/target/nonce 앞 8자리 표시. 실제 자동 실행 여부는 동일 R16 재설치 테스트에서 nonce 변경과 active 확인.
- 독립 전체 ZIP 58파일. R15 대비 변경 9개(양쪽 background.js, 양쪽 manifest.json, PREPARE shared_external.js/panel.html, README_FIRST.txt, _INSTALLER/install.ps1, integrity.json); 나머지 49개 raw ZIP record 동일. SHIPPING 업무 버전 0.46.3 그대로, version_name에 R16 추가. R13 자동 추적·기존 재고·포장·인쇄·주문·송장 로직 그대로. 운영 자료 변경 없음. release ID24/revision16, 679561 bytes, SHA256 6c2b3ca7931498f2a943b27b3ef2558910f853a5e2dc3f1cf2bbad895126f49b, journal ID53. 기존 원본 보존.
- 검증: 변경 CRC 9, checksum 6, 전체 SHA/크기, 58 central, 49개 raw 동일, JS 3개 구문, updater 모의 8개(중복/실제 manifest ack/active 보류·재개/구버전/최초 등록/동일 버전 nonce/작업창/미저장), installer 정적 10개, 대시보드 모의 3개. Linux Chromium 실제 확장 테스트는 ERR_BLOCKED_BY_ADMINISTRATOR 정책으로 차단, 우회하지 않음. 실제 Windows PowerShell, Chrome file fetch/alarm/reload/재연결 미검증. R16을 처음 한 번 적용하고 R16 동일 CMD 다시 실행(업무 없음)하여 현장 검증. 자동 갱신 성공 전이라고 명시, 무인 신규 최초 설치를 주장하지 않음.

---
# 최신 배포: 2026-12-12 PREPARE V0.90.29 R15 / SHIPPING V0.46.3

## 2026-12-12 — R15 Chrome 종료 폐기, 개별 확장 Reload 자동 요청
- R14 현장 실패: Chrome 창은 정상 닫혔으나 background 프로세스 잔류, 45초 후 FAILED / ROLLED_BACK_OR_UNCHANGED. 파일 교체 이전 중단. 사용자 명시: Chrome 전체 종료 없이 동일 CMD로 신규/기존 PC 설치 및 확장 갱신.
- R15는 R13 설치 스크립트 기반으로 R14 전체 Chrome 종료/재시작 완전 제거. 기존 package 검증, timestamp 백업, 원자적 폴더 교체, 기존 ID 탐색, Native 등록, 롤백 유지. 설치 후 chrome://extensions 열고 표준 Windows UI Automation으로 Document 및 등록된 ID+상품명(정확히 88커머스 송장 자동등록 / 88커머스 송장출력 준비) 카드의 유일한 Reload 버튼을 확인, SHIPPING→PREPARE 순 Invoke. 중복 후보나 ID/버튼 미확인 시 임의 클릭 금지. 강제 종료·좌표·무작위 키·다른 확장 변경·Chrome 설정 변경 없음. 한국어 PowerShell UTF-8 BOM. Chrome 개발자 모드가 이미 Reload 버튼을 노출해야 하며 신규 미등록 확장은 최초 Load unpacked 사용자 승인 필요. 자동 요청 완료와 실제 로드 성공 구분(Desktop report PREPARE_RELOAD/SHIPPING_RELOAD, 실제 R15 대시보드 확인). 최초 등록까지 무인 완료라고 주장하지 않음.
- R14 대시보드 runtime version_name/SHIPPING 활성화 확인 코드 유지, 새 웹 배포 불필요. 기존 명시적 서버 연결 유지, 다른 PC 자동 탈취/주문 자동 실행 금지. 운영 주문·재고·송장 데이터 변경 없음.
- 독립 전체 ZIP 58개, R14 대비 변경 5개(manifest.json, panel.html, README_FIRST.txt, _INSTALLER/install.ps1, integrity.json), 나머지 53개 raw ZIP record 일치. R13 업무/15분 추적/포장/인쇄/재고/SHIPPING 코드 그대로. release ID23/revision15, 576425 bytes, SHA256 80a5f4d1ac264cc49ba6a488026205f0604df7a688fd8f6d40dea3b27f4298f8, journal ID52. R14/13 원본 보존.
- 검증: 원본 hash, 변경 파일 CRC/manifest SHA, ZIP 전체 hash/크기, 58개 central, 원본 53개 raw record 동일, 설치 순서/정확한 ID·이름/단일 후보/Chrome 종료 제거/롤백 등 정적 검사 10개 통과. README 상충하는 구버전 설치 안내 정정 후 최종 ZIP SHA 검증. 실제 Windows PowerShell/UIA/Chrome 버전별 접근성 노출과 Reload 실행은 미검증. 테스트: 기존 업무 종료 후 Chrome 열린 상태로 R15 CMD, 확장 관리 탭에서 두 요청 확인 후 대시보드 실제 R15 확인. UIA 미노출이면 오류 그대로 보고, 수동 예외 또는 최초 등록 외 routine 수동 새로고침 불필요 목표.

---
# 최신 배포: 2026-12-12 PREPARE V0.90.29 R14 / SHIPPING V0.46.3

## 2026-12-12 — R14 기존 PC 설치 CMD 실행 시 Chrome 자동 정상 종료·재시작
- 사용자 현장: R12→R13 설치 로그상 기존 PREPARE/SHIPPING ID 감지, 파일 설치 완료. 실제 확장 변경은 수동 새로고침 후 이루어졌음. 사용자 요청: 매번 수동 새로고침하지 않도록 구현.
- R14 install.ps1: 패키지/기존 설치 검증 후 현 Windows 세션 Chrome 실행 파일 확인, 일반 창 종료 요청(CloseMainWindow) 후 모든 Chrome 프로세스 종료 확인. 45초 이내 정상 종료되지 않으면 파일 교체 전 중단, 강제 종료 없음. Chrome 재개 감지 시 staging 이후 교체 차단. 기존 백업/원자적 교체/무결성/Native 설정/롤백 유지. 정상 설치 후 Chrome 실행 요청, 이전 실행 상태면 --restore-last-session, 대시보드 자동 열기. 신규 또는 미등록 확장은 chrome://extensions 열고 최초 Load unpacked 필요. 기존 확장 ID·프로필 변경/제거 없음. 실행 중 주문·인쇄·편집은 사용자가 먼저 종료해야 함. Chrome 백그라운드 프로세스/종료 확인창 등으로 종료가 안 되면 직접 정상 종료 후 재실행. Chrome 실행 요청과 실제 로드 검증은 별도.
- PREPARE shared_external.js ping 응답에 실제 getManifest().version_name, SHIPPING 관리 API 조회 결과(버전·활성 여부) 추가, status에 versionName 추가. 대시보드 index.html commit 8d61166bb42a8e6b26d931609521ffce379e3665 Vercel 성공: 실제 실행 리비전과 최신 설치본 비교, SHIPPING 활성·중복 여부, 기존 서버/타이머 상태 별도 표기. 서버 연결은 기존 사용자 명시적 연결 유지, 다른 PC 자동 탈취나 주문 자동 실행 금지.
- 전체 독립 ZIP 58파일, 변경 6개(shared_external.js, manifest.json, panel.html, README_FIRST.txt, _INSTALLER/install.ps1, integrity.json), 나머지 52개 raw ZIP record 동일. R13 tracking.js/shared_writer.js/shared_bridge.js, 재고·포장·인쇄·주문·SHIPPING 전부 동일. release ID22/revision14, 574048 bytes, SHA256 ac07258573da9e6a535705424480b14e8a1eeb1c389ede29429f5ecd706c9efa, journal ID51. R13 ID21 보존.
- 검증: 원본 SHA, 변경 CRC 6개, checksum 3개, 전체 ZIP SHA/길이 및 중앙 디렉터리 58개, 원본 52개 raw 동일, PS 설치 순서/강제 종료 금지/롤백 등 정적 검사 8개, 실제 후보 JS ping 정상/오류 모의 테스트, 대시보드 정상·구버전·비활성·중복 판정 테스트. Windows PowerShell 실행/실제 Chrome 정상 종료·재시작·확장 적용/Native/서버 동기화는 현장 미검증. 사용자 테스트: 기존 업무 종료 후 R14 CMD, Chrome 자동 재시작 후 대시보드 실행 중 PREPARE R14와 SHIPPING 활성 확인, 필요한 경우 공통 서버 연결. 수동 확장 새로고침은 정상 기존 설치에서는 불필요하도록 구현했으나 현장 확인 필요.
- 운영 주문·재고·송장 자료 변경 없음. 재고 자동 차감 개선은 여전히 별도 미해결.

---
# 최신 배포: 2026-12-11 PREPARE V0.90.29 R13 / SHIPPING V0.46.3

## 2026-12-11 — R13 15분 자동 추적 복구 (재고/주문/인쇄 로직 변경 금지)
- 현장 검증 실패: 18:54:48 수동 조회 뒤 19:34까지 조회 기록 없음, 서버 rev302, 대기15/완료155건, lease 18:57 만료. 사용자가 수동 조회 도중 로젠 탭을 닫았으므로 No tab with id 오류는 당시 수동 조작 가능성. Chrome 타이머 미발화와 서버 연결 선행 실패는 현장 구분 불가.
- R13: tracking.js에 15분 Chrome alarm + 1분 watchdog(예약 누락 복구만, 1분마다 업무 실행하지 않음), 동일 예약 유지, 대기/연결 없을 때 중지, 연결 재등록, 자동/수동 시도·종료·실패 기록 로컬 health, 실시간 Chrome 다음 예약 조회. Native wake 오류가 Chrome alarm을 지우지 않음. 기존 trackTab()의 탭 없을 때 자동 새 창, 기존 송장 검증/중복 방지/SHIPPING 처리 유지. 조회 중 닫힌 탭은 다음 예약에서 재시도.
- shared_writer.js / shared_bridge.js: 만료된 동일 소유자·토큰·revision만 admin RPC commerce_auto_bridge_resume_tracking_r13로 복구(신규 마이그레이션, anon 호출 불가, 관리자 확인, snapshot/revision 불변). 다른 PC의 토큰 자동 탈취 금지, 새 PC는 기존 대시보드의 공통 서버 연결로 명시적 전환. 인증 갱신만으로 기존 PC가 새 작업 토큰을 탈취하지 않도록 분리. 연결 실패 시 같은 토큰은 재시도, 저장 실패는 기존 보호 유지. shared_external.js 상태 조회에 현재 PC alarm/health 전달.
- 대시보드 index.html commit 569bdce79693103983011289cdfb35c3f93e50ce: 최근 자동/수동 조회 시도 및 종료·오류, 다음 실제 Chrome 알람, ON/OFF/예약 여부, Native 오류 표시. 기존 R12 호환. 
- 전체 독립 ZIP 58파일, 변경 9개(tracking.js, shared_writer.js, shared_bridge.js, shared_external.js, manifest.json, panel.html, README_FIRST.txt, installer/install.ps1, integrity.json), 나머지 49개 raw record 원본과 동일. R12의 재고 계산/확정, 포장수량, 인쇄 미리보기, 로젠 수기 송장, SHIPPING 전부 그대로. ZIP server release ID21/revision13, 568612 bytes, SHA256 15c10143c9a46cfaefba894ab2c4d014d218d40c75b343b8ecd9bef9eec83fdb, server journal ID50. R12 ID20 보존.
- 검증: 원본 R12 SHA, 수정 원본 CRC, 변경 JS 4개 구문, 변경 checksum, 전체 ZIP SHA/길이, 무변경 raw records, central 58개, 7개 수정 stored CRC, 모의 테스트 9개(예약 생성·유지·누락 복구·native 실패 독립·연결 해제·재연결·동일 토큰 복구·타 PC 탈취 거부·실패 기록) 통과. RPC SQL 정의/권한 확인. 실제 Chrome 15분 발화/Windows Native host runtime/현장 배송처리 미검증. Chrome 완전 종료 후 Native 권한 오류는 아직 원인 확정 및 현장 해결되지 않음.
- 사용자 테스트: 기존 작업 종료 후 Chrome 닫고 R13 전체 ZIP 설치, 확장 둘 reload, 대시보드 재접속, 이 PC 공통 서버 연결 1회. 15분 자동추적 ON/실제 예약 시각 확인 후 수동 조회 없이 Chrome/PC 켜둠. 재고 자동 차감은 별도 수정으로 분리; 이번에는 운영 주문/재고 데이터 변경 없음.

---
# 최신 설치본 R12 — 포장수량 단위 구분 · 실물 인쇄 전 미리보기 (2026-12-11)
- **발행** PREPARE 0.90.29 R12 / SHIPPING 0.46.3, server release **ID20 revision12**, 독립 전체 ZIP `store_3/88_COMMERCE_UNIFIED_PREPARE09029_SHIPPING0463_R12.zip` (540327 bytes, SHA256 `be9d90887ec71049ea3f74d75134d661b460b482e720307f9bd67b6bc66563ff`).
- **사용자 현장 사례**: 지마켓 더팜 쑥쑥아르기닌 20g 15포 1개 옵션 3개 주문, 최종 출력 문서 3통 정상. 최초 포장지시 3통을 1개당 기준으로 해석해 9통 첫 출력. **서버 수정**: 스토어3 공통 자료 rev298→299, 해당 옵션 개당 규칙 3통→1통, 주문수량 3개 전체 규칙 3통은 그대로; 다른 원주문·재고·송장저널 155건 전부 보존. PC lease 만료 후 CAS 트랜잭션 수정 및 과거 rev298 자동 보관.
- **자동화 코드 수정**: 미확정 다수량 신규 품목은 최초 입력을 **주문 전체 총 포장량**으로 해석, 정확히 나눌 수 있는 단순 정수 단위만 1개당 기본값 자동 산출. 수량별 특수형/분수는 기존 별도 규칙 보호. 수동 주문별 수정창 '이번 주문 총 포장수량' 안내, 변경 규칙에 대해 개당도 저장할지는 확인. 상품관리 개당/주문 전체량 표시 분리, 중복 이력 규칙은 UI에서만 숨기고 저장 원본 유지.
- **인쇄 전 승인**: PREPARE 자동/수동 차용결제+포장지시 PDF 실물 인쇄 전 HTML/A4 미리보기 및 '이대로 인쇄', '포장지시 다시 수정'(편집 복귀 후 재승인), '인쇄 취소'. 승인 전 포장지시서 네이티브 프린터 호출 금지. 확정된 과거 작업의 출력물은 미리보기 가능하지만 편집 금지. **카페24 원본 자동인쇄는 기존 독립 상위 단계**이며 승인창 전에 발생할 수 있음.
- **범위**: 58개 ZIP 파일 중 panel.js, product_manager.js, panel.html, manifest, _INSTALLER/install.ps1, README_FIRST, integrity 변경 7개. 나머지 51개 ZIP 원본 바이트 동일; R11 로젠 수기 분할송장, R10 server-first, SHIPPING 0.46.3, 재고/중복 송장 로직 그대로.
- **검증 상태**: ZIP/JS 구문/CRC/변경파일 SHA, 51개 레코드 바이트 동일, 3개→총3통→개당1통 로직 및 승인/수정/취소 UI 모의 동작 통과. **Windows PC 실제 설치와 프린터/A4 출력·로젠 전체 실행 검증 전**. 사용자 설치 후 미리보기에서 수정 선택·재승인 테스트 필요.
- 세부 기록: `docs/88_COMMERCE_WORKLOG.md` R12 항목.

# 최신 설치본 R11 — 로젠 수기 분할배송 송장 인식 (2026-12-11)
- **최신** PREPARE 0.90.29 R11 / SHIPPING 0.46.3, 서버 릴리스 ID19 revision11, 전체 독립 ZIP `store_3/88_COMMERCE_UNIFIED_PREPARE09029_SHIPPING0463_R11.zip` (517789 bytes, SHA256 `4b4362ad93fa6757a0d32faa5c77b9ff1703c381339f43855bd366bdf894887c`).
- **발생**: 12/10 로젠 출력완료 17건 중 주문번호 형식 불일치 1건으로 `logenAudit` 중단. 사용자가 뉴케어 2박스 무게로 인해 1건을 별도 수기 송장 발행한 사실 확인. 그 송장이 문제 행인지 주문번호 실물 직접 확인은 미완료.
- **해결**: 출력완료이고 11자리 유효 운송장번호·접수일이 정상인 비표준 주문번호 행은 수기 송장으로 따로 분류하고 기존/신규 카페24 대조에서 제외. 로젠 송장 자체를 삭제하거나 재등록하지 않음. 원주문 매칭·중복 전송·중복 송장 번호는 기존 엄격한 확인 유지, 불명확한 원주문 수기 라벨은 안전 중단.
- **R10 유지**: 모든 PC는 서버 최신 자료 우선, 로컬 데이터 자동 안전 백업, 진행 중 작업 덮어쓰기 금지. SHIPPING 0.46.3과 재고/포장/주문 수집·자동계산 코드 유지. 기존 데이터 rev282/저널155 건 건드리지 않음.
- **변경 파일 6개**: logen_audit.js, PREPARE manifest.json, PREPARE panel.html, _INSTALLER/install.ps1(리비전 표시), README_FIRST.txt, _INSTALLER/integrity.json. 그 외 ZIP 52파일 원본 바이트 동일.
- **검증**: JS 문법/수기 송장 및 안전차단 모의 검사/ZIP CRC·SHA/서버 릴리스 해시 성공. 실제 로젠 화면 17행 대조 및 Windows 설치는 **미검증**. 현장 검증 전 자동화 결과를 성공 확정하지 않음.
- 상세: `docs/88_COMMERCE_WORKLOG.md` R11 항목.

# 최신 설치본 R10 — 서버 우선 PC 전환 동기화 (2026-12-11)
- **배포**: PREPARE 0.90.29 R10 / SHIPPING 0.46.3, 서버 최신 설치 release ID18 revision 10. 전체 독립 ZIP `store_3/88_COMMERCE_UNIFIED_PREPARE09029_SHIPPING0463_R10.zip` 505370 bytes / SHA256 `2f11c2141bc04805e9295220bc52fbc7d287bc3c7c640bd288c34cc97b0bc495`.
- **목적**: A/B 여러 PC에서 로컬에 오래된 확정 기록이 있어도 **서버 최신 스냅샷을 기준으로 연결**. 2026-12-10 정상 작업 서버 snapshot rev270 보존. 기존 R9의 로컬/서버 내용 차이 발생 시 강제 중단하는 `sharedReconcile`을 변경. 유휴 PC만 서버 스냅샷 자동 수신; 변경 전 로컬 자료는 `sharedLocalSafetyBackupV10:timestamp` 키로 백업하고 적용 해시 검증. 로컬→서버 자동 업로드 분기 제거. 진행 중인 prepJob/autoBusy 등은 차단. 서버 롤백 감지 및 이력 손실 방지 제약 유지.
- **변경 파일 6개만**: shared_bridge.js, PREPARE manifest.json(표시 R10), panel.html(라벨), R9 install.ps1(배너/결과 리비전만), README_FIRST.txt, integrity.json. 나머지 52개 ZIP 엔트리 원본 동일, SHIPPING 0.46.3 변경 없음. R9 ID17 및 이전 백업 모두 보존.
- **검증**: 완전 ZIP 58개, 변경 파일 CRC/SHA, 원본 기타 52개 압축 바이트 동일, JS 구문, PC 연결 5가지 모의 시나리오, 서버 발행 해시 재검증 통과. **Windows 설치/Chrome 실제 양 PC 서버 동기화는 아직 미검증**. 설치 후 반드시 두 확장 새로고침하고 대시보드 새 탭 재접속, 서버 버전과 자료 일치 확인. 서버 기준본 재등록 금지.
- 세부 기록: `docs/88_COMMERCE_WORKLOG.md` 의 R10 항목.

# 최신 설치본 R9 (설치 프로그램 전용, 2026-12-10)
## 2026-12-10 — R9 통합 설치 전용 개선: 신규/기존 PC 공통 독립 설치
- 사용자 현장 오류: 새 PC에 파일 폴더가 있으나 Chrome 등록 ID를 못 찾아 `Paste the PREPARE extension ID (32 letters a-p)`에서 정지. 사용자 명시 요구: 매 버전 전체 설치본, 이전 버전 설치 필요 없이 신규/기존 PC 동일 파일로 설치 가능해야 함.
- R8 ID16 원본에서 **_INSTALLER/install.ps1, README_FIRST.txt 두 파일만 변경**. PREPARE 화면/manifest/JS 및 SHIPPING 전부 바이트 동일, integrity.json 동일. PREPARE 실제 표시 0.90.29 R8, SHIPPING 0.46.3, 통합 설치 리비전 R9. R7 철회 및 R8/정상 원본 보존.
- 설치 스크립트: 패키지 manifest 및 integrity.json에서 두 버전을 동적으로 읽고 고정 버전·고정 54개 파일수 의존 제거. 실제 Chrome 프로필 등록을 폴더 존재 여부와 구분, ID 자동 검색 및 미등록 시 Chromium Windows UTF-16LE 경로 SHA256 기반 ID 계산(키가 있으면 해당 키 사용), 기존 Native Messaging setup으로 자동 등록 및 레지스트리/host 경로/허용 origin 확인. ID Read-Host 입력 제거. 등록된 확장은 ID 유지/새로고침, 미등록은 Chrome 공식 Load unpacked 최초 1회만 필요. 기존 백업·단계별 해시 검증·롤백·신규 파일 설치·부분 설치·동일 버전 재설치·상위 버전 다운그레이드 차단 보존. 설치 자체가 주문/재고/송장 작업을 실행하지 않음.
- 검증: 원본 서버 ZIP SHA-256/크기 확인; 변경 파일의 CRC, 중앙 디렉터리 58개, 기존 프로그램 포함 463070바이트 prefix 동일, integrity.json 동일, 서버 저장 SHA-256/크기 일치. 경로 기반 ID 계산은 Chromium 원본 규칙 및 구 host.json의 기존 UTF-16LE ID와 대조. Windows PowerShell 실제 실행/Chrome 등록/Native Messaging runtime/공통 서버 동기화는 현장 미검증.
- 발행: ID17, revision 9, `store_3/88_COMMERCE_UNIFIED_PREPARE09029_SHIPPING0463_R9.zip`, 490224 bytes, SHA256 bca53f2a58465826232ca7c08a43d5ef97bdd2c7a6b1086ac14588ba327b841b. 서버 journal ID43. 기존 대시보드 최신 ZIP 경로 유지.
- **앞으로 매 릴리스 전체 독립 설치 ZIP 필수.** 특정 구버전 설치를 요구하는 패치 전용 배포 금지. 신규 PC/부분 설치/기존 구버전/동일 버전 재설치 테스트를 릴리스 검증에 포함. Chrome 최초 로드/새로고침과 실제 Windows 검증은 별도. 원클릭 대시보드 자동 패치 철회 지시를 되살리지 않음.

# 현재 최신 설치본 — 상품·재고 화면 가독성 전용 R8 (2026-12-10)
- **PREPARE V0.90.29 R8 / SHIPPING V0.46.3**. 서버 발행 ID16, ZIP `store_3/88_COMMERCE_UNIFIED_PREPARE09029_SHIPPING0463_R8.zip` (478914 bytes, SHA256 d935cae5147066bc3eff3f09bae4e7851095f9c1c1c80973fbfe7b4a2a9ba006).
- **R6 ID14를 기반으로 오직 화면 CSS/열폭/버전 표시만 변경**, 업무 계산·주문 수집·로젠·재고·송장·저장·동기화 코드 바이트 그대로. R7 잘못된 제품별 최소단위 허용 로직은 포함되지 않음. R7 철회 기록은 유효하며 R6 원본 보존.
- 새 화면: 표 자체 스크롤(고정 열 제목/상품명), 중앙 최대 폭 제한, 재고/이번 준비량 색 구별, 행 간격·입력칸·폰트 크기 개선. 실 Windows/Chrome 현장 검증 전, 이후 R6 업무로직 미해결 과제는 그대로.
- 자세한 개발·검증·출시 기록: docs/88_COMMERCE_WORKLOG.md 의 'R8 화면 가독성 개선'.
- 사용자 지시: 이 작업과 무관한 테스트 로젠 삭제 이력은 **무시하고 어떠한 자동 복구·송장 재등록 등의 로직도 추가하지 않는다**.

# 최우선 보완 규칙 — 제품별 BOX 구성·최소 결제단위 (2026-12-09)
## 2026-12-09 — 사용자 추가 정정: 1BOX 구성과 최소 결제·준비단위는 상품별로 설정
- **전 제품 공통 1BOX=2통 아님**: 플래티넘파이토 대마종자유는 **1BOX=2통**이지만, 바로타민 키즈 엘더베리는 **1BOX=3통**. 바로타민은 1통을 **1/3BOX**로 표현할 수 있다.
- **최소 결제·준비단위는 상품마다 다름**: 대마종자유는 사용자 확정 **1BOX**. 바로타민 키즈 엘더베리는 업무 정책에 따라 **1/3BOX(1통)일 수도 1BOX일 수도 있음** — 이 메시지에서는 어느 쪽인지 확정하지 않았으므로 고정값으로 저장하거나 자동 추정하지 않는다.
- **최소단위와 판매/포장 분수는 서로 다른 값**: 1/3BOX 주문·포장 옵션이 존재한다고 최소 결제단위까지 자동으로 1/3BOX가 되는 것은 아님.
- **향후 공통 설계**: 제품별 실물 키 → 해당 제품 BOX 당 통 수 → 해당 제품에서 확인된 최소 결제·준비단위 → 옵션별 판매·포장 수량을 별도 필드로 관리한다. 서로 다른 제품의 BOX 환산 수 또는 최소단위를 전파·복사하지 않는다. 동일 실물의 옵션간 최소단위 불일치 시 임의 수정을 하지 말고 상품 기준 설정과 대조·확인한다.
- **이전 진술의 범위 정정**: '동일 상품 모든 옵션 최소단위 1BOX'는 대마종자유에만 확정된 구체 규칙이다. 모든 상품에 1BOX를 강제하면 안 된다. 어떤 상품은 1/3BOX도 최소단위가 될 수 있다.
- **중단 지시 유지**: 요구사항만 기록한다. R7 철회 유지, 새 PREPARE 코드·ZIP 발행/운영 데이터 수정 없음. 서버 최신 발행은 R6 ID14로 유지.

# 최우선 사용자 확정 규칙 / R7 철회 (2026-12-09)
- 플래티넘파이토 대마종자유는 90정=90캡슐, 1BOX=2통이며 모든 옵션의 최소 결제·준비단위는 공통 **1BOX**. 기존 1통은 잘못된 입력으로 사용자 정정. 반통(1/2BOX)은 주문 판매/포장량이지 구매 최소단위가 아님.
- 다른 옵션 최소단위 공존을 허용했던 R7은 **요구사항 반대로 구현되어 철회**, 서버 installer release ID15는 삭제되고 ZIP 바이트는 감사용만 보존. **새 파일 개발·배포 중단**. 서버 최신 다운로드는 R6 ID14, 정상 원본 ID7 별도 보존.
- 운영 데이터 변경 금지. 향후 재개 시 전체 옵션의 공통 최소단위, 공통 실물 재고, 판매옵션별 출고량을 분리 검증. 이전 R7 최신이라고 적힌 기록은 철회 전 자료.

# 88커머스 Codex 영구 인수인계 / 기준 상태

최종 확인 시점: 2026-12-09 (KST). 관리 저장소: `chicoon88/staff_management` (main).
이 문서는 **다른 채팅에서도 다시 설명하지 않고 개발을 이어가기 위한 기준 문서**다. 대화 메모나 추측보다 사용자 최신 승인과 실제 코드/서버 결과를 우선한다.

## 1. 변경 불가 기준
- 사용자 확정 정상 작동 버전: **PREPARE V0.90.29**, **SHIPPING V0.46.3**.
- 사용자가 **V0.90.29 이후 요청한 변경을 전부 취소**했다. V0.90.30, V0.90.31 또는 원클릭 자동 패치·그 시점 이후의 미검증 기능을 새 요청 없이 도입하지 않는다.
- 새 작업 요청 전에는 이 상태를 유지한다. 버전만 높여 새 기능을 만들거나 기존 로직·데이터를 삭제하지 않는다.
- 이 프로젝트의 직원/급여관리 기능은 별개다. 배송자동화 수정이 직원관리 로직을 건드리면 안 된다.

## 2. 확인된 저장소·배포 정보
- GitHub: https://github.com/chicoon88/staff_management
- 주요 운영 대시보드: `index.html` (단일 HTML 파일, 버전·패키지 조회/UI 포함).
- GitHub `index.html`은 2026-12-09에 PREPARE 0.90.29 당시 상태로 롤백. 기록 커밋: `c17329fb50e5ed313c9b56a13cd675e3f72edb11`.
- 롤백된 `index.html`의 blob SHA: `39c96c85c032cca2a8c2bad1c06672af9f5dd247`.
- 서버: Supabase 프로젝트 `gxdimhvslurvniwughrs`, 88커머스 store_id=`3`.
- 최신 패키지 발행 등록: `public.commerce_installer_releases`, 파일 원문 별도 보관: `public.commerce_installer_payloads`. 다운로드는 프로젝트의 Storage/서버 폴백 경로를 사용한다. 실제 접근 인증·권한은 해당 배포 설정에 따름.
- 사용자 승인 버전의 발행 ID `7`; `prepare_version=0.90.29`, `shipping_version=0.46.3`.
- **최신 개발 설치 ZIP (2026-12-09)**: PREPARE V0.90.29 R7 / SHIPPING V0.46.3, 서버 release **ID15**, `store_3/88_COMMERCE_UNIFIED_PREPARE09029_SHIPPING0463_R7.zip` (489245 bytes, SHA256 `c812d3b3f8b9467f3fd121a658b3a6a28f32164ad111e980410d87b2ecc60475`). 동일 실물의 서로 다른 옵션 최소 결제단위 때문에 발생하던 '설정 다름/공통 재고 확인' 충돌을 분리, 최소 결제단위는 옵션별 보존, 물리 재고 공유. 대마종자유 1BOX+1통+1통+4개×1통 = 총 4BOX, 그중 주문 4개 = 2BOX 검증. 이전 정상 R0 ID7 / R6 ID14 보존, 운영 데이터 불변. 실Windows/로젠/인쇄/재고차감 현장 검증 전. 옵션별 최소 단위가 혼재하면 안전한 BOX 반올림을 기본으로 두지만 부분결제 상품은 추가 검증 필요.
- **현재 최신 설치본 2026-12-09**: PREPARE **V0.90.29 R6** / SHIPPING **V0.46.3**, Supabase 설치 릴리스 **ID14**. `store_3/88_COMMERCE_UNIFIED_PREPARE09029_SHIPPING0463_R6.zip`, 473339 bytes, SHA256 `ef438af95a006b58a75921b13ff6b7cd99aa1331fe45dc132152b87ec054645a`. **기존 정상 원본 ID7 보존**. 재고 27개 스냅샷 → 실물 그룹 26개, 다옵션 9그룹, 포스파티딜세린 99/97의 이력 검증 후 97통 공통 조회, 메디폼 4종 0개로 정상 인식. 동종 판매 옵션은 공통 재고+옵션별 출고 수량 구분, 규격/맛/단위 충돌은 안전 차단. 운영 DB의 원래 스냅샷은 자동 파괴/수정하지 않음. Chrome `version_name`으로 UI 표시 최신화. **실제 Windows 자동화 현장 검증 전**. R5는 미발행 초안, R4 이하 구 개발본.
- **최신 통합 ZIP 개발본 (2026-12-09)**: `R4`, 서버 release ID **13**, `store_3/88_COMMERCE_UNIFIED_PREPARE09029_SHIPPING0463_R4.zip`, 441210 bytes, SHA-256 `0edc7ad6a0739da9c1ba09d0d0cb79f94d1634d825e7962785663047ccf68fa0`. R3 공통 재고 자동 계산 유지 + 신규·불명확·배송보류·수동 편집 행만 첫 주문 확인창에 표시하는 **행별 공통 처리** 추가. 수동 전체 편집과 주문별 배송보류 로직 유지. 실제 PC 통합 테스트 전. 릴리스 ID7 정상 원본 변경 없음. R1/2/3은 중간 개발본.
- **현재 최신 개발 수정본 (2026-12-09)**: `R3`, 서버 release ID **12**, `store_3/88_COMMERCE_UNIFIED_PREPARE09029_SHIPPING0463_R3.zip` (440660 bytes / SHA-256 `cbed84bc5a320778e2710e3800a3ccdf72418e9373fd09b2fe91b588f84f84d6`). 저장 실재고 양수·확정 0에 대한 전체 상품 공통 재입력 생략, 확인된 포장지시 목록 자동 생략(강제 사용자 편집은 유지). 대마종자유 이름·재고 연결 R2 패치도 포함. **아직 실 Windows 검증 전**. 정상 작동 원본 release ID7 유지. R1 ID10/R2 ID11은 중간 개발본이며 최신이 아님.
- 2026-12-09 현장 재고 식별/팝업 개선 **R2 수정본 release ID 11** 추가: `store_3/88_COMMERCE_UNIFIED_PREPARE09029_SHIPPING0463_R2.zip`, 440588 bytes, SHA256 `86f99500a757f6123b79e1515f345a211d5bb8939fcdba13c91fa4e8a4c83281`. 현재 서버 최신 발행 대상은 R2이나 **실제 Windows/Chrome 동작 미검증**. R1보다 후속 수정이며 사용자 정상 기준 release 7 별도 보존. 2026-12-09 화면의 현장 PREPARE V0.90.26은 이 R2가 설치되지 않은 상태.
- 사용자 승인 정상 기준본은 release ID `7`로 **보존**한다. 2026-12-09 별도 신규 요청으로 재고 반복 입력 개선을 추가한 **개발 수정본 R1**을 release ID `10`으로 발행했다. 버전 라벨은 동일하나 release_revision=1이며 Windows 실환경 검증 전이다. `store_3/88_COMMERCE_UNIFIED_PREPARE09029_SHIPPING0463_R1.zip` / SHA-256 `e6743552c64ffe39ce7eeb62972937716950a34ae3585b636725742c1d5448fd`. 대시보드는 서버 발행 목록상 R1을 최신으로 표시한다. R1과 정상 기준본을 혼동하지 말 것.

- 패키지 파일 경로: `store_3/88_COMMERCE_UNIFIED_PREPARE09029_SHIPPING0463.zip`
- 크기: `334304` bytes, SHA-256: `ff1b92d8c61e09780ee22254bcfe16c42f3bd7e2d6877222e37fd113b8989599`.
- 2026-12-09 DB 검증: 저장된 ZIP 실제 디코딩 파일 크기와 SHA-256 모두 발행 등록값과 일치.
- V0.90.30과 V0.90.31의 *최신 발행 등록* (ID 8, 9)은 제거함. 과거 ZIP payload는 안전을 위해 보존; 이를 최신판으로 복원/배포하지 말 것.
- 서버 최신 발행 목록 변경은 이미 설치된 PC의 Chrome 확장/Windows Native Messaging 호스트를 자동 다운그레이드하지 않는다. PC 설치본은 현장 재설치 검증이 별도로 필요하다.

## 3. 시스템 구성과 과거 운영 맥락 (기준본보다 최신 요구로 해석 금지)
- 카페24에서 주문 Excel/ZIP 수집 -> PREPARE 포장지시/준비·재고 관련 작업 -> 로젠 택배 XLSX 전송 -> 출력 완료 감지 및 Cafe24 송장 처리, 대시보드 서버 동기화.
- Windows Chrome 확장프로그램, 로컬 Native Messaging 호스트, 대시보드/서버가 함께 동작한다. 웹 단독 코드 변경으로 Windows 자동인쇄·파일 처리까지 검증했다고 주장할 수 없다.
- 주문번호/배송 단위로 중복 송장 등록, 중복 출력, 재고 중복 차감 방지 중요. 일요일에는 택배 출하하지 않는 운영 정책이 있음.
- 기존 기록/재고/포장 규칙과 서버 저널을 임의 삭제하거나 초기화 금지. 최소 결제 단위·포장 단위, 상품 옵션 등은 실제 최종 설정을 우선 확인해야 함.
- 이 내용은 과거 대화의 맥락 설명이지, V0.90.29에 존재하지 않는 기능을 새로 구현하라는 지시가 아니다. 실제 구현 범위는 승인 ZIP을 열어 확인할 것.

## 4. 확정된 롤백/오류 이력
- 사용자 보고: V0.90.30의 신규 주문 포장지시서 PDF 자동인쇄 실패; 진단 메시지 `Error when communicating with the native messaging host.`
- 사용자 보고: 일부 PREPARE 버튼 무반응, 원클릭 자동 업데이트 버튼 무반응, 재고 준비 확인창 반복. 이들은 V0.90.29 이후 수정 시도와 연관된 미검증 문제이다.
- 위 기능의 '구현 완료' 보고는 잘못된 보고로 인정됨. **후속 수정 시도는 사용자 지시로 모두 폐기**.
- 원클릭 자동 업데이트 대시보드 변경 4커밋은 GitHub `index.html`에서 되돌림. 새로운 원클릭 패치 개발은 취소 상태.
- 주문 수집, 로젠 전송 등의 로그에 성공 메시지가 있어도 PDF 출력과 end-to-end 작업 성공 증거는 아니다.

## 5. 코드와 설치본 작업 시 유의할 점
- 이 GitHub 저장소가 PREPARE/SHIPPING 확장 전체 소스를 개별 파일로 포함한다고 *가정하지 않는다*. 실제 파일 목록과 ZIP 내용을 먼저 조사하라.
- [서버 인수인계](88_SERVER_HANDOFF.md)의 최신 정식 ZIP을 권위 있는 배포본으로 사용하고 각 컴포넌트 버전·설치 스크립트·파일 해시를 추적하라.
- Cloud Codex만으로 운영 PC의 Chrome 확장, Native Messaging, 실제 프린터, Cafe24/로젠 인증 상태를 그대로 재현할 수 없을 수 있다. 클라우드 검증과 실제 PC 실동작 검증을 분리하라.
- 서버 비밀키/운영 고객정보를 코드·채팅에 포함하지 않는다. 최소 권한 환경 변수/커넥터로 관리한다.
- 어떠한 배포도 승인 기준을 무단 변경하지 않는다. 새 기능 개발은 반드시 새로운 사용자 명시 요청과 변경 영향 검토 이후에 한다.

## 6. 새 Codex 채팅 첫 작업
1. `AGENTS.md`, 본 문서, `docs/88_COMMERCE_WORKLOG.md`를 읽는다.
2. GitHub 최신 코드와 Supabase의 최신 정식 발행본을 대조한다. Release 7은 이전 롤백 기준이다.
3. PREPARE/SHIPPING 소스 및 ZIP 접근 가능 여부, 빌드·테스트 가능 여부를 구분하여 보고한다.
4. 사용자의 *현재* 요청만 구현한다. 취소된 요구사항을 되살리지 않는다.
5. 완료 후 작업 로그를 갱신하고 실제 검증 가능 범위와 남은 확인 사항을 남긴다.
