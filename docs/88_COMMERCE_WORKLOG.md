# 88커머스 작업/인수인계 로그

본 파일은 Codex 작업 후 **실제 한 작업만** 간결히 추가한다. 말로만 완료하거나 동작 확인 없는 기능을 성공 처리하지 않는다. 새 채팅에서는 최신 항목부터 읽는다.

## 2026-12-28 — 당일 통합 출력 최신 상품 분류와 응답 개선
정식 설치본 PREPARE 0.91.19 / SHIPPING 0.46.28, 내부 R110. SHA-256 3765cc0765c652be723de6f9c60c29028c60c7cfd321791b48d3b4c7af5a4e1f.
메디터치의 현재 상품 설정과 재고는 결제, 기존 준비 계획은 차용임을 서버에서 확인했다. 당일 통합 미리보기·PDF 저장·인쇄는 명확히 연결된 같은 상품의 현재 분류로 묶고, 확정 챙김과 기존 차감 기록 및 보관 PDF는 그대로 보존한다. 설정이 충돌하면 분류를 추측하지 않는다.
통합 문서 준비에서 포장 배정 결과를 재사용하고 상품·재고 목록 재렌더링을 제외한다. 상품 설정은 계산 범위 안에서 같은 그룹 조회를 재사용하며, 처리 단계가 화면에 표시된다. 동일 본문일 때만 기존 PDF 재사용을 허용한다. 주문·송장·확정 재고 서버 데이터 직접 수정 없음.
메디터치 5개·합산·수량 정정·출력 경로·포장 HTML·미출고/송장 차감 회귀 검사, CRC, 59개 체크섬 및 전체 JS 구문 검사 통과. 실제 Windows 첫 PDF 및 프린터 소요 시간과 팝업 재발 여부 미확인.

## 2026-12-28 — 프리미엄 유산균 준비 수량의 BOX 환산 표시
- 두 옵션의 최소 결제단위 1통 저장 확인. 1/2는 BOX 표시에서 1통이었다. 통 입력칸에 1/2를 넣었을 때 오류를 재현하고, 화면에 1통 (1/2), 반 BOX는 숫자 1 안내 추가. 기존 설정과 재고·출고 로직 유지.
- 두 옵션의 단품 1통, 패키지 2통, 합산 3통과 타상품 무변경 검증. CRC·59개 체크섬·전체 JS 검사. Windows 현장 사용 미검증.
- 정식 설치본 R109 PREPARE 0.91.18 / SHIPPING 0.46.28 발행 #116 및 서버 저장 데이터 확인. 인수인계 갱신.

## 2026-12-28 — 예약 이월 확인 대기 및 실제 출고 표기
- 12:30 예약의 카페24 엑셀 수집 후 PREPARE 공통 서버 작업권 갱신 실패를 확인했다. 이월 확인 대기 중 작업권 만료가 유력하며 다른 PC 인수 증거는 없다.
- PREPARE는 이월 확인을 기다리는 동안 원래 탭과 예약 작업권만 갱신한다. 확인 후 기존 예약을 재검증하고 2분 이상 대기 시 주문을 재조회·재수집한다. 미출고는 다음 포장지시에 포함하며, 실제 전량 발송 완료 후에만 이월 해제 및 미차감분을 차감한다는 안내를 추가했다. 기존 주문·송장·재고 자료는 직접 수정하지 않았다.
- R108 PREPARE 0.91.17 / SHIPPING 0.46.28 서버 발행 #115 및 저장 데이터 SHA·길이 확인. CRC·59개 체크섬, 전체 JS 구문과 장시간 대기/취소/다른 기기/작업 탭 종료, 일반·이월 차감 모의 검증 통과. 실제 Windows 설치·예약·출고 미검증. 서버 인수인계 갱신.

## 2026-12-28 — 근로자현황 결근 및 Excel 다운로드 수정
- 두 약국에 월간 스케줄의 결근 일수·날짜를 자동 O열 기록으로 추가하고, 병가 표기와 수기로 저장한 값 또는 빈칸의 우선권은 유지.
- 양 약국의 12월 원본과 수정 자료로 22행·12행 오류 재현. 빈 셀 경계를 제한하고 월별 신규 직원 행은 다운로드 사본에만 추가.
- 양 약국의 행·수식·직원 순서 재현 검사, 수기 O열, 테스트 XLSX 재열기 및 스크립트 36개 구문 검증. 실운영 브라우저/데스크톱 Excel 확인은 별도.
- 웹 2026.12.28_2 Vercel 성공. 소스 `78777cc55db4bd092e84bf93325b7b24930affc5`. 서버 인수인계 갱신.

## 2026-12-28 — 급여표 다운로드 신규 직원 반영
- 현재 귀속월에 재직한 해당 업장 직원 중 원본 XLSM에 없는 직원을 표의 빈 직원 행으로 다운로드 사본에 반영한다. 지급 자료는 직원 ID로 확인하고 미확정 칸은 공란으로 둔다. 빈 행 부족·동명이인은 안내한다.
- 서버 원본 저장, 지급기록, 기존 승인·수기값과 배송 자동화는 기존 동작 유지. XLSM 샘플 2개 재열기와 기존 값·수식·서식·매크로 보존, 스크립트 36개 구문 검증. 실운영 다운로드와 데스크톱 Excel은 미검증.
- 웹 2026.12.28_1 Vercel 성공. 소스 `ef6140fc1c3b363b3b572833198910841f3da522`. 서버 인수인계 갱신.

## 2026-12-24 — 연차 요약 및 배송 자동화 진단
- 전체 현황의 연차·반차가 근로시간과 동일한 계산 함수 사용. 예약 주문 집계와 송장 추적의 진단을 구별하며 최근 보고와 직전 중단을 각각 표시.
- 웹 2026.12.24_23 Vercel 성공. 소스 `59773a58fe52013694b34e9079995433d440abe4`. 서버 인수인계와 작업기록 #283. 실제 Windows 예약 및 실주문 실행은 미검증.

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

## 2026-12-09 — 반복 재고 입력 개선 통합 ZIP R1 생성·서버 발행
- **사용자 신규 요청**: 매 주문마다 기존 제품의 실재고를 반복 입력하지 않도록, 과거 저장한 재고 및 확정 이력을 재사용. 플래티넘 파이토 대마종자유 사례를 포함해 모든 제품 공통 적용.
- **원본**: 기존 정상 설치 ZIP `88_COMMERCE_UNIFIED_PREPARE09029_SHIPPING0463.zip` (서버 release id=7, SHA-256 `ff1b92d8c61e09780ee22254bcfe16c42f3bd7e2d6877222e37fd113b8989599`) 그대로 보존.
- **수정 파일**: PREPARE `88_PREPARE/extension/panel.js` 의 `confirmInventory()`에서 이미 등록된 정확한 재고가 있고 추가 준비량이 0인 제품을 팝업에서 생략, 저장된 실재고로 `invPlan`을 자동 계산. 미등록/충돌/부족/추가 준비 필요 제품은 기존 확인창 유지. 동일 주문 범위의 기존 확정 이력은 `sameInventoryBatch`로 보호. `_INSTALLER/integrity.json`의 panel.js 해시 동기화. SHIPPING 코드는 일절 수정하지 않음.
- **새 ZIP**: `88_COMMERCE_UNIFIED_PREPARE09029_SHIPPING0463_R1.zip` — 429631 bytes, SHA-256 `e6743552c64ffe39ce7eeb62972937716950a34ae3585b636725742c1d5448fd`, SHA-256 검증 후 Supabase store_id=3 **release id=10**으로 별도 발행. V0.90.29 / SHIPPING V0.46.3, release_revision=1.
- **코드/패키지 검증**: 패치 코드 JavaScript 구문 검사 통과, ZIP 58개 파일 압축 해제 및 CRC 검사 통과, 설치 스크립트/manifest 버전 일치 확인, 서버 저장 ZIP 전체 SHA-256/바이트 길이 확인, 발행 목록 최상단 R1 확인.
- **현장 검증 미완료**: 실제 Windows Chrome 확장 재시작, Native Messaging, Cafe24/로젠, PDF 출력, 대마종자유 사례 및 모든 제품 주문 실동작 테스트 미실시. **운영 검증 완료라고 표기하지 말 것.**
- **기능 경계**: 현재 재고가 수요에 충분해 실제 추가로 챙길 필요가 없으면 입력창 생략. 추가 준비가 필요하거나 수량 충돌이면 작업자가 확인한다. PDF 출력 사실만으로 실제 물품 준비 완료나 재고 차감을 추정하지 않는다.
- **다운로드**: 88커머스 대시보드 관리자 화면의 [최신 통합 설치파일 다운로드]가 R1을 선택하도록 서버 릴리스 등록됨. 기존 정상 원본은 과거 버전 다운로드로 유지. 대시보드 코드 작업현황 패치: `903e1d30db5912fb520e8e74e0c1874b99dc1325`.

## 2026-12-09 — R2 재고 식별·반복 주문 확인창 개선 (서버 발행)
- **사용자 현장 증거**: 2026-12-09 21:26 KST 스크린샷의 설치된 PREPARE는 **V0.90.26**. R1이 아니라 이전 PC 설치본이 실행 중임. 화면에서 대마종자유 장기 상품명은 "기본" 옵션으로 1/2 포장 필요, 재고는 "미확인", 구매 필요 1BOX로 오표시.
- **서버 실제 상태 검증**: shared_state rev206에 `플래티넘파이토 대마종자유 1100 / 90정 / BOX = 1/2`, BOX 구성 2통, 2026-12-09 04:37Z 재고 확정 조정 이력 존재. 긴 카페24 상품명은 별도 `prepItemSettings` 항목으로 `기본` 규격이어서 동일 실물 재고가 다른 키로 분리됨. 운영 재고는 새로 생성/수정하지 않음.
- **첫 팝업 원인**: `reviewOrders()`가 자동 실행 때 포장규칙을 모두 확인했더라도 주문 전부를 확인창으로 열도록 구현되어 있었음. 배송보류 체크는 해당 팝업의 기능이지 재고 미확인 자체의 원인은 아님. 실제 서버 포장규칙 전부 `confirmed=true`.
- **R2 신규 코드**:
  - `88_PREPARE/extension/prepare_list.js`: 긴 판매 상품명/기본 규격이 기존 단축 실물명/규격과 **강한 공통 이름 접두부, 1BOX 구성통수 일치, 정·캡슐 개수 일치** 및 맛·규격 마커 검사를 통과하면 기존 정규 상품 키/규격으로 연결하는 **공통 보수적 매칭 규칙**을 추가. 유사한 다른 60정 규격은 합치지 않음. 임의 합산/재고 복제 없음.
  - `88_PREPARE/extension/panel.js`: 자동 주문 수집에서 포장규칙이 완전히 확정되고 이미 배송보류된 주문·수동 수정이 없을 때에만 `reviewOrders()` 반복 팝업 생략. 확인되지 않은 규칙·배송보류·수동 편집은 기존 창 유지. R1의 신뢰 가능한 저장 재고와 이번 주문의 추가 준비량 0이면 입력 팝업 생략하는 로직 유지.
  - `_INSTALLER/integrity.json`의 변경 JS SHA-256 해시 갱신. SHIPPING V0.46.3 원본과 다른 PREPARE 스크립트 유지.
- **테스트**: 실제 서버의 두 대마종자유 상품설정을 복제한 테스트에서 긴 상품명이 `플래티넘파이토 대마종자유 1100 / 90정 / 2통-BOX`로 매칭. 60정 잘못 병합하지 않음을 별도 확인. `prepSummary`는 이번 필요량을 1통(1/2 BOX)로 계산. 수정 JS 파싱 통과, 모든 ZIP 58 파일 압축/CRC 통과, 54개 파일 해시 목록 존재, Supabase 저장 ZIP 전체 SHA/크기 일치.
- **배포**: `88_COMMERCE_UNIFIED_PREPARE09029_SHIPPING0463_R2.zip`, release id **11**, revision R2, 440588 bytes, SHA-256 `86f99500a757f6123b79e1515f345a211d5bb8939fcdba13c91fa4e8a4c83281`. 대시보드 최신 다운로드 발행 목록에서 R2가 우선. 서버 실제 재고/주문/송장 이력 변경 없음. 정상 원본 release ID 7 보존.
- **현장 검증 필요**: 설치된 V0.90.26 PC에서 R2 패키지 설치, Chrome 확장 새로고침 뒤 PREPARE V0.90.29 확인, 실제 주문에서 첫 주문 확인창 자동 생략/대마종자유 초기 재고 1/2 및 추가 구매 0 확인, 기존 배송보류 수동 편집, 재고 확정 후 기대 잔여 0, 로젠/Native Messaging/인쇄와 중복방지 정상 동작. **현장 성공이라고 아직 말하지 않는다.**

## 2026-12-09 — R3 전체 상품 공통 재고·반복 확인창 개선 ZIP 발행
- 사용자 현장 문의: 신규 광동 이가엔탑 외 기존 상품도 반복 팝업, 대마종자유만 따로 수정한 것인지 확인 요청. **R2는 특정 대마종자유 연결 시나리오를 자세히 검증했으나 전상품 팝업 동작은 충분히 고치지 못했다는 점 확인.**
- 서버 운영 데이터 읽기 검사: 2026-12-09 최신 주문의 8종 모두 `packRules[상품명].confirmed = true`. 현재 재고(실제 서버값): 더팜 쑥쑥아르기닌/300g 110통, 경옥 프리미엄골드/20g 998BOX, 대마종자유/90정 1/2BOX, 맑은하루 더덕 배도라지/20g15개 0통, 빼빼다이어트/파인애플 0통, 징코큐 젠시아/60정 0BOX, 신규 광동 이가엔탑/기본 0BOX. 일부 동일 판매명/실물명이 다름.
- **원인 A — 첫 번째 화면**: `reviewOrders()`가 확정된 `packRules`가 있어도 목록 전체를 반복 노출. R2의 생략조건은 `autoBusy===true`에만 적용되어 수동 인쇄 버튼의 일반 작업에서는 계속 열릴 수 있었음.
- **원인 B — 두 번째 화면**: R2 `confirmInventory()`의 `plan.bring!=='0'` 조건 때문에 **저장된 재고가 0인 기존 상품, 추가 구매·차용이 필요한 기존 상품**을 모두 재고 입력창으로 돌림. 실제 미확인재고와 확정된 0을 구분하지 못하는 UX.
- **R3 수정 파일**: `88_PREPARE/extension/panel.js`, `_INSTALLER/integrity.json`. `reviewOrders(forceReview=false)`로 변경해 완전히 확인된 규칙이고 배송보류/수동 변경이 없는 주문은 자동화/일반 실행 모두 목록 확인창 생략. 명시적 사용자 편집 `reviewOrders(true)`와 규칙 충돌의 수동 편집은 유지. `confirmInventory()`는 저장된 **유효한 양수·0 재고 모두** `invCalculate()`로 재계산 후 반복 실재고 입력 생략. 새 제품/재고 미확인/단위 충돌/허용할 수 없는 부족은 팝업 유지. 필요한 준비 수량 `bring`은 자동 계산하되 물리적 실재고를 임의 차감하거나 실제 구매 완료로 기록하지 않음.
- **신규 파일 및 서버 배포**: `store_3/88_COMMERCE_UNIFIED_PREPARE09029_SHIPPING0463_R3.zip` = 440660 bytes, SHA-256 `cbed84bc5a320778e2710e3800a3ccdf72418e9373fd09b2fe91b588f84f84d6`; PREPARE V0.90.29 R3 / SHIPPING V0.46.3, Supabase installer release **ID 12**. 원본 R0(ID7), R1(ID10), R2(ID11) 보존. 서버 최신 다운로드 대상 R3.
- **테스트**: 수정된 실제 `confirmInventory` 필터 코드를 mock 주문/저장재고 110, 0, 미등록, 충돌에 적용해 양수·확정 0 자동 처리, 미등록·충돌 확인 유지, 0일 때 필요한 준비수량 1 계산을 확인. 수정 JS 구문 검사 통과, ZIP 전체 58개 파일 CRC 통과, 설치 스크립트와 확장 manifest 버전 확인, 서버 저장 ZIP 전체 SHA/크기 일치.
- **미검증**: 실제 운영 Windows PC 설치·카페24/로젠·Native Messaging·인쇄·송장·실재고 중복차감·다른 PC 동기화. **R3 설치 후 실제 PC 테스트 전에는 '정상작동 검증 완료'라고 보고하지 말 것.** 2026-12-09 스크린샷상 PC 화면은 PREPARE V0.90.26 구버전이므로 실제 PC에 최신 ZIP 설치 후 테스트해야 함.

## 2026-12-09 — R4 전 상품 공통 팝업 행별 표시·재고 재입력 방지 최신 설치본
- **사용자 요구**: 광동 이가엔탑 같은 신규 상품만 확인 대상이어야 하며 기존 판매제품을 매번 포장규칙·재고 팝업에서 되묻지 않아야 함. 기존 상품 하나만 고치는 방식 금지.
- **추가로 발견한 R3 결함**: 첫 팝업 `reviewOrders()`는 신규/미확정 상품이 1개만 있어도 주문 전체 목록을 보여주므로 다른 기존 상품들이 함께 나타남.
- **R4 공통 수정**: `reviewOrders()`에 `reviewFocus` 행별 판별 추가. 신규·미확정 포장규칙, 기존 배송보류, 사용자 수동 편집/오버라이드 대상 **해당 행만 화면에 표시**, 이미 확정되어 변경 없는 일반 상품 행은 숨김. **주문 전체 행과 주문별 배송보류 저장 처리 데이터는 유지**하여 주문단위 배송보류를 깨지 않음. 사용자가 직접 포장지시/품절 편집을 열면 `reviewOrders(true)`로 전체 행 표시.
- **R3 수정 모두 포함**: 기존 재고가 양수 또는 확정 0인 경우 일괄 자동 계산하고 재고 반복 입력을 생략. 필요한 추가 결제·차용량은 `invCalculate`로 계속 계산. 재고 미확인, 동일 상품 규격 충돌, 허용 불가 부족은 확인창 유지. 대마종자유 긴 이름/90정 재고 연결 R2도 유지.
- **개발 ZIP 발행**: `88_COMMERCE_UNIFIED_PREPARE09029_SHIPPING0463_R4.zip`, Supabase 최신 릴리스 ID=**13**, PREPARE 0.90.29 revision4 / SHIPPING 0.46.3, **441210 bytes**, SHA-256 `0edc7ad6a0739da9c1ba09d0d0cb79f94d1634d825e7962785663047ccf68fa0`.
- **변경 파일**: R3 대비 `88_PREPARE/extension/panel.js`, `_INSTALLER/integrity.json`만 변경. 나머지 56개 파일 압축 데이터까지 R3과 동일. 원본 정상 V0.90.29 release7, R1/2/3 모두 보존, 실제 서버 주문·송장·재고 변경하지 않음.
- **검증 내용**: R3 전체 58파일 CRC 검사 통과. R4 변경 2파일 CRC/manifest SHA 일치, 기존 56파일 R3와 바이너리 동일, ZIP 전체 서버 SHA/크기 일치, 수정 JS 구문 확인. 실제 `reviewFocus` 코드에 기존확정/미확정/배송보류 샘플을 넣어 표시는 [숨김,표시,표시], 명시적 수동 편집은 [표시,표시,표시] 확인.
- **현장 미검증**: 스크린샷 당시 PREPARE V0.90.26은 R4 미설치 상태. 현재 운영 PC에 R4 설치 후 실제 카페24·로젠·포장지시 PDF·재고 차감/배송보류 테스트 필수. **실제 Windows 실행 성공 검증이라고 주장하지 말 것.**

## 2026-12-09 — R6 재고 전체 로직 점검·수정 및 서버 발행 (전 상품 공통)
- **사용자 요구**: 포스파티딜세린만 별도 예외로 고치지 말고, 제품명이 같고 옵션만 다른 상품을 한 제품 아래 관리하면서 기존 재고 오류 전반 수정. 중간 코드 오류에서 작업을 중단하지 말고 실제 작동 가능한 통합 ZIP 완성.
- **운영 DB 읽기 전수검증**: 88커머스 store_id 3, 서버 공유 snapshot revision 226의 재고 27개 기록·26개 실물 상품군. 포스파티딜세린 동일 제품 1개 30회분=99통(12/6), 2개 30회분=97통(12/9). 97통의 수량 조정 이력에 99→97이 있어 **97통을 최신 확정 물리적 재고로 선택**, 합산 196통 금지. 서버 저장 기록은 변경/삭제하지 않음.
- **제품 단위 묶기**: 판매 수량 접두부가 물리적 상품 규격과 별도일 때 `1개 30회분`·`2개 30회분`은 `30회분` 한 실물 재고로 정규화. `1개`, `2BOX`, `1통` 같은 **수량만 뜻하는 옵션**도 해당 제품 `기본` 물리 규격으로 묶음. 판매 옵션별 규칙(포장 1통/2통)과 출고 수량은 유지. 맛·정/회분/중량·크기 등 물리적으로 다른 규격은 임의 병합 금지.
- **실제 9개 다옵션 실물군 매칭 확인**: 더팜 쑥쑥아르기닌, 대마종자유, 맑은하루 더덕배도라지, 링티 아이, 바로타민키즈 엘더베리맛, 경옥 프리미엄골드, 징코큐 젠시아, 포스파티딜세린, 연년익수춘 경옥고. 단위 구성 상이하면 기존 관련 로직의 확인창 유지.
- **R5 개발 중 발견한 추가 오류**: 다중 스냅샷 해결 함수가 `BOX`와 `통`만 유효 단위로 보아 `개` 단위의 메디폼 4종 저장 재고 0개를 모두 '통합 미확인'으로 잘못 표시. R6는 **모든 일치하는 물리적 단위를 그대로 수용**, 단위 불일치나 실제 BOX 변환 충돌은 자동 합산·자동 변환하지 않음.
- **R6 전수 재계산**: 실제 저장 재고 27건 → 실물 그룹 26개, 충돌 0건, 포스파티딜세린 공통 97통, 메디폼 4종의 저장 0개 정상 인식. 서로 다른 30회분/60회분, BOX 구성 차이, 맛이 다른 상품은 별도 처리 확인.
- **저장 시뮬레이션**: 운영 DB를 건드리지 않고 실제 `queuePhysicalCount` 코드 + 운영 스냅샷 복사본으로 테스트. 포스파티딜세린 97통에서 +1 시 두 옵션 구형 스냅샷이 **한 공통 실재고 98통 기록**으로 정리되고 과거 두 원본 키는 조정 이력(`previous`)에 보존. 나머지 25종 값 불변. 오래된 화면 중복수정 거부 및 음수 재고 차단 확인.
- **버전 표시 오류 수정**: `panel.html`의 고정 V0.90.26 표기를 V0.90.29 R6로 보정, `manifest.json`의 `version_name=0.90.29 R6`와 PREPARE UI 동적 표시 연결. 실제 확장 `version=0.90.29` / SHIPPING `0.46.3` 유지.
- **신규 통합 ZIP**: `store_3/88_COMMERCE_UNIFIED_PREPARE09029_SHIPPING0463_R6.zip`, 서버 릴리스 **ID 14**, 수정 리비전 R6, 473339 bytes, SHA-256 `ef438af95a006b58a75921b13ff6b7cd99aa1331fe45dc132152b87ec054645a`. `R5`는 작성 중 검증본으로만 저장되었고 최신 발행 이력에는 없음. 기존 정상 원본 R0 ID7 및 개발 R1~R4 원본 보존.
- **정적 검증**: ZIP 전체 58개 파일 CRC 정상, 변경 파일 5개 및 내부 무결성 manifest SHA 일치, 서버 파일 SHA-256/크기 일치, PowerShell 설치 스크립트 버전 확인, 수정 JS 구문 정상, 기존 SHIPPING 바이트 변경 없음.
- **현장 미검증**: 실제 Windows PC 확장 재설치/새로고침, 화면에서 단일 그룹 표시, 기존 97통 반영 및 실제 출고 후 차감, 주문·송장·PDF/Native Messaging·다른 PC 동기화. **코드 검증은 완료지만 현장 사용 성공은 아직 검증하지 않았음.**
- **작업 원칙**: 동일 실물의 '서버 저장 과거 값'은 보존하고 R6 설치 시 읽기에서 공통 재고로 보여줌. 최초 수량 직접 수정/확정 시 여러 옵션의 구형 기록을 한 최신 물리 재고 키로 안전하게 정리. 검증 안 된 다른 상품·단위는 강제 합산 안 함.

## 2026-12-09 — 대시보드 최신 버전 자동 인수인계 다운로드 추가
- 사용자 요청: 채팅 전환 시 사용자가 버전 숫자를 바꿔 입력하지 않도록, **최신 통합 ZIP 다운로드처럼 대시보드에서 버튼 한 번으로 최신 인수인계 파일 생성·다운로드**. 버전 변동마다 수동 문구 변경 금지.
- 기존 기능 조사: index.html에 `commerceJournalExport`와 `commerceJournalFullText`가 있었으나, 서버 기준본·작업기록을 읽을 뿐 **최신 발행 ZIP 버전/ID/파일명/SHA-256을 실시간으로 포함하지 않음**. 대시보드 최신 작업 현황에도 구형 재고 이슈 문구가 고정되어 있었음.
- 수정 코드: GitHub `index.html`, commit `c58c933bd9757865709ca68ff837142d89a79cb1`.
- 구현: 최신 설치 ZIP 버튼 **바로 옆**에 `최신 인수인계 파일 다운로드 (.md)` 추가, 기존 프로젝트 현황과 작업기록 영역의 인수인계 버튼도 갱신. `새 채팅 시작 문구 복사` 버튼 추가.
- 인수인계 파일: `88_Commerce_Latest_Handoff.md`를 **버튼 클릭 시 서버 직접 조회**해 생성. `commerce_installer_releases` 최신 발행 ID/prepare·shipping 버전/R revision/ZIP 경로·이름/크기/SHA·발행일, `commerce_project_master` 최신 전체 기준본, `commerce_project_journal` 누적 전 건 및 pending/blocked 기록, GitHub 프로젝트 영구 문서 링크, 새 채팅 시작 문구 자동 포함.
- 서버 발행은 **기존 ZIP 발행 데이터**를 사용하므로 다음 R7/R8 이후에도 버전을 수동 입력/수정할 필요 없음. 파일은 요청 당시 스냅샷; 새 채팅에서 서버 실시간 재확인하도록 문구 포함.
- 관리 기능은 기존 `isAppAdmin() && isCommerceStore()` 조건 및 기존 Supabase RLS를 유지하며, 일반 사용자에게 작업 기록이나 ZIP 경로를 노출하도록 변경하지 않음.
- 기존 `최신 통합 설치파일 다운로드` 버튼/ZIP 발행 목록과 PREPARE·SHIPPING 로직은 변경하지 않음.
- 확인: GitHub 코드 파일 갱신 성공, 새/이전 버전 가상 자료로 Markdown 동적 생성/다음 버전 반영 테스트 통과. 서버 발행 기준 현재 R6 ID14. **Vercel 실제 배포 반영, 관리자 브라우저에서 버튼 클릭 및 다운로드 성공 여부는 아직 검증하지 못함**. 외부 사이트 연결 제한으로 배포 URL에서 신코드 확인 불가.
- 한계: ChatGPT 대화 전체를 자동으로 전사·저장하는 기능은 아님. 작업자가 서버 작업기록/기준본을 갱신해야 인수인계에 반영됨.

## 2026-12-09 — R7 대마종자유 포함 전체 상품 공통 재고와 옵션별 최소 결제단위 분리
- **사용자 현장 정정**: 대마종자유 최하단 옵션은 1/2BOX씩 주문 4건이므로 실제 포장지시 **2BOX**가 맞음. 나머지 1BOX+1통+1통=2BOX, 전체 합계 4BOX(1BOX=2통). 이 수치 자체는 오류가 아니므로 그대로 유지해야 함.
- **실제 R6 코드 원인**: `prepSummary`에서 동일한 실물 상품의 `minimum`이 다르면 `g.invalid=true`로 처리해 주문·재고 전체가 '설정 충돌'로 됨. `product_manager.js` 역시 최소 결제단위(min) 차이를 공통 재고 설정 충돌과 동일하게 표시. `panel.js/savePrepInputs()`는 한 옵션의 최소 결제단위를 바꾸면 같은 실물 그룹 내 다른 옵션까지 강제로 덮어쓰는 로직 보유.
- **R7 코드 수정**:
  - `prepare_list.js`: 같은 실제 이름·규격·BOX 구성의 옵션은 최소 결제단위가 서로 달라도 **한 물리 재고 및 주문 수량 그룹**으로 계산. 필요한 결제/차용 수량은 그룹 내 BOX 설정이 하나라도 있으면 보수적으로 1BOX 단위로 계산. 실제 BOX 구성 수가 다르면 자동 합산하지 않고 따로 분리·확인.
  - `product_manager.js`: 공통 재고 충돌 판단에서 `min` 차이를 제외하고 `type/key/variant/box` 실제 물리 조건만 확인. 옵션별 min 차이는 '옵션별 결제단위 · 재고 공통'으로 표시.
  - `panel.js`: 다른 옵션의 최소 결제단위를 자동으로 일괄 변경하는 로직 제거. 수동 옵션 설정은 각 옵션별로 유지.
  - `manifest.json` 버전 표시 `0.90.29 R7`, `panel.html` 표시 수정. SHIPPING 0.46.3 그대로 유지.
- **실제 서버 설정 기반 테스트**: 긴 90캡슐 상품명과 1개 90정 옵션이 둘 다 공통 `플래티넘파이토 대마종자유 1100/90정/2통BOX`로 인식되며 최소결제단위는 기존 tube/box로 서로 다름. 1BOX+1통+1통+4건×1통(=2BOX)을 하나의 실물로 계산해 **총 4BOX**, 최하단 4건 별도 계산 **2BOX**, 미확인 0건. 실제 BOX 구성수가 바뀐 옵션은 같은 실물로 무조건 합치지 않도록 시험. `savePrepInputs` 모의 저장 테스트에서 서로 다른 결제단위 tube/box 유지 및 다른 제품 설정 원본 보존 확인.
- **발행 결과**: PREPARE V0.90.29 **R7** / SHIPPING V0.46.3, Supabase release **ID15**. 파일 `88_COMMERCE_UNIFIED_PREPARE09029_SHIPPING0463_R7.zip`, 서버 경로 `store_3/88_COMMERCE_UNIFIED_PREPARE09029_SHIPPING0463_R7.zip`, **489245 bytes**, SHA-256 `c812d3b3f8b9467f3fd121a658b3a6a28f32164ad111e980410d87b2ecc60475`. 원본 정상 ID7와 R6 ID14 보존.
- **무결성**: 서버 저장 ZIP 전체 SHA/크기 일치, 58개 전체 ZIP 파일 CRC 검사 통과, 수정 JS 파싱 검사 완료, SHIPPING 파일 변경 없음. 서버 기존 실제 재고·주문·송장 이력 직접 변경하지 않음.
- **남은 중요한 제약**: 물리 재고 정규화는 저장된 과거 raw 설정명을 강제로 변경하는 것이 아니라 읽기/주문 계산 중 canonical name + variant로 연결. 저장 원본 key가 다르더라도 `prepConfig` 조회는 같은 실물로 처리. 실제 Windows 상품관리 화면, 재고 수정 후 다른 PC 반영, 주문 출력 및 송장·재고 중복방지 회귀 검증 **미완료**. 서로 다른 최소 결제단위를 가진 미래 상품은 보수적 BOX 계산이 적합한지 업무 규칙 재확인 필요(바로타민 키즈 등 부분결제 가능 상품). 새로운 상품마다 자동 BOX 강제가 최적이라는 보장은 없으므로 이상 수량을 임의 확정하지 말 것.

## 2026-12-09 — 긴급 정정: R7 철회 및 개발 중단 (가장 최신 규칙)
- **사용자 직접 정정**: 플래티넘파이토 대마종자유 1100의 90캡슐=90정, 1BOX=2통. 기존 입력된 1통 최소 결제·준비단위는 잘못된 값이며 사용자가 1BOX로 정정함. **같은 실물 제품의 판매 옵션은 모두 동일한 최소 결제·준비단위 1BOX**가 맞다. 옵션별 최소단위가 서로 달라도 된다는 가정은 폐기. 1/2BOX는 포장·판매 수량 표기이며 구매 최소단위 1/2BOX 허용이 아님.
- 앞서 R7은 다른 최소단위의 공존을 허용하고 제품 설정 충돌을 해제했는데 **요구사항과 반대되는 잘못된 수정**. 사용자 지시대로 추가 파일 작성·코드 수정·배포 중단.
- Supabase 설치본 발행 릴리스 **ID15 R7은 공개 최신 목록에서 삭제(철회)**. ZIP payload는 감사용으로 남겨두었으나 재배포/설치 금지. 현재 발행 최신 **ID14 R6** (PREPARE 0.90.29 R6 / SHIPPING 0.46.3). 원본 정상 ZIP ID7 유지.
- 서버 상품·재고·주문·송장 데이터는 변경하지 않음. 기존 서버 설정에 잘못된 1통이 남아 있을 수 있으며, 사용자 PC 수정 사항의 실제 서버 저장 확인과 구분해야 함.
- 다음 개발에서 모든 옵션 동일 최소단위, 공통 재고·실물 키, 주문별 1/2BOX 포장 수량, 재고 최종 저장, 다중 PC 동기화 등 규칙 일치 검증 필요. 현재는 개발 중지 상태.
- **주의**: 아래의 과거 R7 발행 완료 문단은 철회 전 기록일 뿐, 유효한 최신 지시가 아님. 이 정정이 우선한다.

## 2026-12-09 — 사용자 추가 정정: 1BOX 구성과 최소 결제·준비단위는 상품별로 설정
- **전 제품 공통 1BOX=2통 아님**: 플래티넘파이토 대마종자유는 **1BOX=2통**이지만, 바로타민 키즈 엘더베리는 **1BOX=3통**. 바로타민은 1통을 **1/3BOX**로 표현할 수 있다.
- **최소 결제·준비단위는 상품마다 다름**: 대마종자유는 사용자 확정 **1BOX**. 바로타민 키즈 엘더베리는 업무 정책에 따라 **1/3BOX(1통)일 수도 1BOX일 수도 있음** — 이 메시지에서는 어느 쪽인지 확정하지 않았으므로 고정값으로 저장하거나 자동 추정하지 않는다.
- **최소단위와 판매/포장 분수는 서로 다른 값**: 1/3BOX 주문·포장 옵션이 존재한다고 최소 결제단위까지 자동으로 1/3BOX가 되는 것은 아님.
- **향후 공통 설계**: 제품별 실물 키 → 해당 제품 BOX 당 통 수 → 해당 제품에서 확인된 최소 결제·준비단위 → 옵션별 판매·포장 수량을 별도 필드로 관리한다. 서로 다른 제품의 BOX 환산 수 또는 최소단위를 전파·복사하지 않는다. 동일 실물의 옵션간 최소단위 불일치 시 임의 수정을 하지 말고 상품 기준 설정과 대조·확인한다.
- **이전 진술의 범위 정정**: '동일 상품 모든 옵션 최소단위 1BOX'는 대마종자유에만 확정된 구체 규칙이다. 모든 상품에 1BOX를 강제하면 안 된다. 어떤 상품은 1/3BOX도 최소단위가 될 수 있다.
- **중단 지시 유지**: 요구사항만 기록한다. R7 철회 유지, 새 PREPARE 코드·ZIP 발행/운영 데이터 수정 없음. 서버 최신 발행은 R6 ID14로 유지.

## 2026-12-10 — R8 화면 가독성 개선 (R6 기반, 업무 로직 변경 0건)
- **사용자 명시 요청**: 내일 자동화 정상 동작을 그대로 확인해야 하므로 **상품·재고 통합관리 화면의 가독성만 수정**. 주문·로젠·송장, 재고·포장 계산, 서버 동기화/저장 로직 및 운영 데이터 변경하지 않음. 사용자가 이번 작업에서 로젠 테스트 건은 신경쓰지 말라고 했으므로 이에 대한 별도 처리·복구·추적 동작을 추가하지 않음.
- **안전한 기준**: 잘못 개발되어 철회된 R7을 사용하지 않고 **기존 R6 ZIP ID14를 직접 기반으로 제작**. PREPARE 기본 버전 0.90.29, SHIPPING 0.46.3 그대로.
- **R8 변경사항 (화면 전용)**: `panel.html`에 읽기 편한 상품·재고관리 CSS/안내줄 추가. 10개 열 모두 유지하면서 폭 재배치(상품명 23%, 실재고 15%, 준비 수량 8%), 화면 최대 너비 약 1570px 제한, 표 내부 세로/가로 스크롤(세로 최대 72vh/780px), 열 제목 sticky, 상품명 열 가로 스크롤 시 고정, 실재고 녹색·준비수량 연갈색 강조, 폰트/행 간격/입력칸 확대. 실물 규격/최소 결제단위/옵션 수량은 **값 변경 없이 원래처럼 표시·편집**.
- **발행 ZIP**: PREPARE V0.90.29 **R8** / SHIPPING V0.46.3, Supabase release **ID16**, 경로 `store_3/88_COMMERCE_UNIFIED_PREPARE09029_SHIPPING0463_R8.zip`, 478914 bytes, SHA256 `d935cae5147066bc3eff3f09bae4e7851095f9c1c1c80973fbfe7b4a2a9ba006`. 대시보드 최신 설치본 다운로드는 release_revision 우선 내림차순으로 R8을 선택하도록 기존 구현되어 있음.
- **변경 파일 정확히 3개**: `88_PREPARE/extension/panel.html`(스타일·열 폭·안내줄·표시 라벨만), `88_PREPARE/extension/manifest.json`(version_name 0.90.29 R8), `_INSTALLER/integrity.json`(변경 파일 SHA). 이 3개 외 **58개 ZIP 내부 파일 중 55개 바이트 동일**. PREPARE의 모든 *.js / SHIPPING·자동화 코드·설치 스크립트 원본 변경 없음.
- **검증**: R6 원본 58개 CRC 전수 통과, 새 ZIP 구조 및 서버 저장 ZIP SHA/크기 확인. HTML에서 새 CSS·안내줄·상품 표 colgroup 폭·버전 표기를 제거하면 R6의 원본 HTML과 **문자 단위까지 일치**. CSS 중괄호 균형 및 스크롤/고정 열 제목 CSS 존재 확인. 설치 ZIP Windows/Chrome 실제 화면 사용·고정 열 제목 동작·데이터 테스트는 **미검증**이며 현장 확인이 필요.
- **중요**: R8은 R6 업무 로직을 완전히 보존하므로 이전 R6의 상품 규칙/재고 관련 미해결 문제를 해결한 것이 **아니다**. R7의 잘못된 최소 결제단위 허용 코드가 포함되어 있지 않음.
- **다음 테스트**: PREPARE R8 설치 후 상품·재고관리 화면에서 스크롤/입력칸 확인, 기존 테스트 방식으로 자동화 전반 실제 작동 확인. 문제가 있으면 서버 release ID14 R6 ZIP으로 돌아갈 수 있도록 원본 보존. 검사 결과는 서버 journal/GitHub worklog에 별도로 기록.


## 이후 작업 기록 템플릿
### YYYY-MM-DD — 작업명
- 사용자 승인 요청/범위:
- 수정 파일/커밋:
- 코드·자동테스트 결과:
- 서버 배포 결과:
- 현장 Windows/Chrome/프린터 실검증:
- 운영 데이터 영향:
- 미완료/다음 작업:

## 2026-12-10 — R9 통합 설치 전용 개선: 신규/기존 PC 공통 독립 설치
- 사용자 현장 오류: 새 PC에 파일 폴더가 있으나 Chrome 등록 ID를 못 찾아 `Paste the PREPARE extension ID (32 letters a-p)`에서 정지. 사용자 명시 요구: 매 버전 전체 설치본, 이전 버전 설치 필요 없이 신규/기존 PC 동일 파일로 설치 가능해야 함.
- R8 ID16 원본에서 **_INSTALLER/install.ps1, README_FIRST.txt 두 파일만 변경**. PREPARE 화면/manifest/JS 및 SHIPPING 전부 바이트 동일, integrity.json 동일. PREPARE 실제 표시 0.90.29 R8, SHIPPING 0.46.3, 통합 설치 리비전 R9. R7 철회 및 R8/정상 원본 보존.
- 설치 스크립트: 패키지 manifest 및 integrity.json에서 두 버전을 동적으로 읽고 고정 버전·고정 54개 파일수 의존 제거. 실제 Chrome 프로필 등록을 폴더 존재 여부와 구분, ID 자동 검색 및 미등록 시 Chromium Windows UTF-16LE 경로 SHA256 기반 ID 계산(키가 있으면 해당 키 사용), 기존 Native Messaging setup으로 자동 등록 및 레지스트리/host 경로/허용 origin 확인. ID Read-Host 입력 제거. 등록된 확장은 ID 유지/새로고침, 미등록은 Chrome 공식 Load unpacked 최초 1회만 필요. 기존 백업·단계별 해시 검증·롤백·신규 파일 설치·부분 설치·동일 버전 재설치·상위 버전 다운그레이드 차단 보존. 설치 자체가 주문/재고/송장 작업을 실행하지 않음.
- 검증: 원본 서버 ZIP SHA-256/크기 확인; 변경 파일의 CRC, 중앙 디렉터리 58개, 기존 프로그램 포함 463070바이트 prefix 동일, integrity.json 동일, 서버 저장 SHA-256/크기 일치. 경로 기반 ID 계산은 Chromium 원본 규칙 및 구 host.json의 기존 UTF-16LE ID와 대조. Windows PowerShell 실제 실행/Chrome 등록/Native Messaging runtime/공통 서버 동기화는 현장 미검증.
- 발행: ID17, revision 9, `store_3/88_COMMERCE_UNIFIED_PREPARE09029_SHIPPING0463_R9.zip`, 490224 bytes, SHA256 bca53f2a58465826232ca7c08a43d5ef97bdd2c7a6b1086ac14588ba327b841b. 서버 journal ID43. 기존 대시보드 최신 ZIP 경로 유지.
- **앞으로 매 릴리스 전체 독립 설치 ZIP 필수.** 특정 구버전 설치를 요구하는 패치 전용 배포 금지. 신규 PC/부분 설치/기존 구버전/동일 버전 재설치 테스트를 릴리스 검증에 포함. Chrome 최초 로드/새로고침과 실제 Windows 검증은 별도. 원클릭 대시보드 자동 패치 철회 지시를 되살리지 않음.

## 2026-12-10 — R9 신규 PC 대시보드 연결 보완 (ZIP 변경 없음)
- 사용자 증상: 이 PC 확장 상태 확인 불가 / Chrome이 이 사이트의 확장 연결을 허용하지 않습니다. 이 메시지는 chrome.runtime.sendMessage 자체가 없을 때 발생. 실제 PC Chrome 등록·활성화·동일 프로필·탭 새로고침 여부는 현장 미확인.
- R9 ZIP의 PREPARE manifest 허용 주소와 dashboard_discovery.js의 동일 출처 및 announce protocol 확인. 확장 0.90.29는 정상적인 discovery 메시지를 내보내도록 되어 있지만 대시보드가 0.90.22~24만 허용하여 0.90.29를 버림. 연결 확인 버전 검사도 0.90.16~23 한정, 특정 PC ID 기본값 존재.
- index.html commit 6c60476d3fa56a4f495ec529131b6259e3459464: discovery와 ping 승인 버전에 0.90.29 추가, 기존 PC 하드코딩 ID 기본값 삭제, 기존 저장 ID/자동 감지 유지, 오류 안내를 Chrome 등록/활성화/프로필 확인으로 구체화. 기존 외부 메시지 인증·실행·주문·재고·인쇄·서버 데이터 로직 변경 없음. R9 ID17 그대로.
- 정적 검증: 수정 bridge JS 파싱, 0.90.29 discovery/ping, 0.90.24 기존 호환, 미승인 0.90.30 거부, 고정 ID 제거. 실제 관리자 Chrome/Native runtime/서버 연결은 미검증. 이 대시보드 수정만으로 미등록 확장 자체를 활성화할 수는 없음. 최초 Chrome Load unpacked 및 동일 Chrome 프로필에서 새 탭 필요. 이후 새 버전 발행 시 bridge 호환/자동 검색도 점검 필수.

## 2026-12-10 — 대시보드 신규 PC 확장 ID 자동 감지 재시도 보완
- 사용자: 기존 자동 감지가 되던 기능이 R9 신규 설치 이후 수동 ID 입력을 요구. R9 CMD 로그는 파일 설치 및 ID 계산 완료, 실제 Chrome 등록/대시보드 감지 성공은 별도.
- 원인 후보 확인: 기존 대시보드 자동 탐색은 화면 진입 시 즉시 및 700ms 뒤 총 2회뿐이고, connect는 ID 감지 전 입력값을 검사하여 중단될 수 있었음. 실제 PC 메시지 누락 원인은 아직 현장 미확인.
- index.html commit 499ee24a22b93087784b9038243fd8c585349319: 초기 announce를 UI 생성 전에도 보존, 최대 8회/300ms 간격 자동 검색, 동시에 들어온 검색 요청 공유, 확장 연결/조회 실행 전 탐색 대기, 자동 확인 ID 우선 적용, 자동 감지 실패 시 기존 수동 입력 예외 경로 유지. 같은 ID 반복 안내 방지. 기존 허용 버전·외부 메시지 인증·업무 로직 변경 없음. R9 통합 ZIP ID17 그대로.
- JS 파싱 및 모의 브라우저 지연 announce(4번째 요청 응답), 동시 요청 공유, 사용자 PC ID 자동 입력 테스트 통과. 실제 사용자 Chrome 및 공통 서버 연결 미검증. 이미 열린 탭은 닫고 새로 열어 현장 검증 필요. Chrome 사이트 접근/활성화 문제는 대시보드에서 우회하지 않음.


## 2026-12-11 — R10 다중 PC 서버 우선 동기화 통합 ZIP 발행
- **사용자 확정**: 2026-12-10 정상 작업한 서버 공통자료(버전 270)를 유일한 최신 기준본으로 사용. PC가 바뀌어도 로컬에 남은 오래된 기록 때문에 연결을 차단하지 않고 서버 기준으로 이어서 작업. 버튼 "이 PC 자료를 공통 기준본으로 최초 등록"은 사용하지 않음.
- **원인**: R9 `shared_bridge.js`의 `sharedReconcile(result)`가 서버와 PC가 모두 달라지면 항상 "서버와 현재 PC에 서로 다른 미저장 작업"을 표시하며 차단. 서버 최신 기준을 조회해도 유휴 PC에 적용하지 못함.
- **R10 수정**: 유휴 PC는 서버 최신 스냅샷을 `sharedApply`로 수신하고, 적용 전 상이한 로컬 자료를 `sharedLocalSafetyBackupV10:<timestamp>`로 자동 백업, 적용 후 해시 일치 검증. 기존 로컬 데이터를 서버에 자동 업로드하는 분기 제거. `prepJob.running`, `prepAutoActive`, `autoBusy/localBusy` 및 적용 중 상태는 적용 차단. 로컬 마지막 동기화 버전보다 서버 버전이 낮으면 기존 안전차단 유지. 로컬에만 있던 이전 송장/준비 확정 기록은 백업 안내.
- **변경 6파일**: `88_PREPARE/extension/shared_bridge.js`, `manifest.json`(version_name=0.90.29 R10), `panel.html`(표시문구), `_INSTALLER/install.ps1`(리비전 표시만), `README_FIRST.txt`, `_INSTALLER/integrity.json`. ZIP 내 그 외 52개 파일의 원본 압축 엔트리와 로컬 헤더 바이트 동일; SHIPPING 0.46.3 전부 변경 없음.
- **배포**: 전체 독립 통합 ZIP `store_3/88_COMMERCE_UNIFIED_PREPARE09029_SHIPPING0463_R10.zip`, 서버 `commerce_installer_releases.id=18`, `release_revision=10`, 505370 bytes, SHA256 `2f11c2141bc04805e9295220bc52fbc7d287bc3c7c640bd288c34cc97b0bc495`; R9 ID17 보존. 서버 저널 ID47.
- **검증**: 원본 58개 ZIP 파일 보존, 중앙디렉터리·변경 stored CRC32·세 파일 SHA256과 integrity 체크섬 일치, bridge JS 구문 통과, 무변경 52개 엔트리 바이트 일치, DB 저장 ZIP SHA/길이 검증, 서버 최신 릴리스 ID18 확인. 모의 5상황(PC 구본 수신/진행 중 작업 차단/동일 자료 연결/서버 과거 버전 차단/PC 보호 기록 백업 알림) 통과.
- **현장 미검증**: 사용자 Windows 설치, 크롬 확장 두 개 새로고침, B→A PC 전환 시 실제 서버 동기화 완료, 주문·송장·재고 end-to-end 회귀 테스트. 코드 정적 검증을 현장 성공으로 주장하지 않음.
- **운영 자료 불변**: `commerce_auto_shared_state` revision 270, 송장 저널 155건, 2026-12-10 16:19 KST 최신 저장 시각 변경 없음.


## 2026-12-11 — R11 로젠 수기 분할배송 출력완료 1건 대조 오류 수정
- **현장 제보/진단**: 2026-12-11 12:40 KST 전체 자동화 `logenAudit` 중단. 12/10 로젠 건수 deleted 15, printed 17, unprinted 0. 출력완료 IBSheet 17행 전부 읽혔으나 `invalidOrders=1`, `invalidInvoices=0`, `missingPrinted=0`, `invalidDates=0`라서 전체 검증 실패.
- **사용자 설명**: 12/10 뉴케어 2BOX 주문은 무거워서 기사님이 못 가져가, 분할 배송용 1건을 엑셀로 수기 등록. 수기 송장의 비표준 카페24 주문번호가 위 1건일 개연성 큼. 단, 진단은 실패행의 실제 주문번호/수령인을 덤프하지 않아 실물 송장과 완전 대조 미완료.
- **R11 변경**: `88_PREPARE/extension/logen_audit.js`에서 출력완료 + 유효한 11자리 운송장 + 주문번호가 `YYYYMMDD-XXXXXXX` 형식이 아닌 행을 수기 등록 송장으로 분리하고 `manualPrinted`/진단 건수 기록. 유효 원주문번호 행만 카페24 `registered/pending` 대조에 사용. 원주문으로 자동 매칭하거나 신규 주문을 임의 추가하지 않음. 비출력행 주문번호 오류, 송장번호 형식·누락, 접수일 불일치, IBSheet 전체 행·건수 대조, 중복 원주문, 중복 운송장 차단 유지. 수기 라벨에 카페24 주문번호가 일부 포함되지만 해당 원주문 원본 행이 없다면 안전 차단.
- **변경파일 6개만**: `88_PREPARE/extension/logen_audit.js`, `manifest.json`(0.90.29 R11 라벨), `panel.html`(R11 라벨), `_INSTALLER/install.ps1`(R11 배너·결과 리비전), `README_FIRST.txt`, `_INSTALLER/integrity.json`. 원본 R10의 나머지 ZIP 52개 엔트리 압축 데이터·로컬 헤더 바이트 동일. SHIPPING 0.46.3, shared_bridge.js R10 서버 우선 동기화, PREPARE 주문/재고 로직 변경 없음.
- **배포**: 전체 독립 ZIP 58파일, `store_3/88_COMMERCE_UNIFIED_PREPARE09029_SHIPPING0463_R11.zip`; release ID **19**, revision **11**, 크기 **517789 bytes**, SHA256 **4b4362ad93fa6757a0d32faa5c77b9ff1703c381339f43855bd366bdf894887c**. R10 ID18/R9 ID17 보존.
- **정적 검증**: JS 구문 파싱, 수기 출력완료행 별도 집계, 빈 주문번호 수기행 별도 집계, 동일 운송장 중복 차단, 수기 라벨과 원주문 중복 가능성 차단, 미출력 비표준 주문 차단, 원주문 중복 차단, 원래 송장·날짜·전체건수 검사 유효 유지. ZIP 중앙디렉터리·stored CRC32, 수정 checksum 세 파일 DB SHA 일치, 미수정 52개 파일 raw ZIP 엔트리 동일, DB ZIP SHA/크기 재검증 통과.
- **현장 미검증**: 사용자 Windows 설치/Chrome 리로드, 실제 12/10 로젠 출력완료 17행에서 수기 1행 정확한 식별, 전체 자동화 추적 및 중복 무발생. 이 검증 전에는 송장 전송 완료로 기록 금지.
- **운영 자료 보호**: 당시 `commerce_auto_shared_state` rev282/SHIPPING 저널155건; R11 발행 과정에서 기존 주문·송장·재고 데이터 수정하지 않음.


## 2026-12-11 — R12 포장수량 단위 분리 + 인쇄 전 미리보기 승인 통합 ZIP 배포
- **사용자 신규 요청**: 지마켓 김선화 주문 '더팜 쑥쑥 아르기닌 청소년 초등학생 키즈 젤리 스틱 20g 15포 1개' 주문 3개를 실제 총 3통으로 포장해야 하는데, 신규 첫 입력 3통을 개당 3통으로 저장해 9통으로 최초 출력. 현재 다시 수정한 3통 출력물은 정상임. 개당 1통 / 주문 3개 총 3통으로 규칙 구분 및 수량별 규칙 중복표시 완화. 사용자 추가 요청: 실제 종이 인쇄 전 포장지시서 A4 미리보기·'이대로 인쇄' 승인, '포장지시 다시 수정' 선택 시 종이 출력 없이 편집 단계로 복귀하여 재미리보기, 취소 지원.
- **R12 포장수량 코드**: 기존 기본 포장규칙이 미확정이고 주문수량>1이면 `ruleKey`는 주문수량별 총량 규칙부터 요청하며, 팝업에 '주문 3개 총 챙길 수량(추가 곱셈 없음)'을 명확하게 표시. 순수 정수 총량이 주문 수량으로 정확히 나뉠 때만 기본 개당 포장규칙을 산출(3통/3=1통). 분수·혼합단위·나누어지지 않는 수량은 별도 수량별 예외로 보존. 편집창은 항상 이번 주문 **총량**을 뜻하도록 명시하고, 저장 시 개당 기본규칙도 바꿀지는 확인창으로 결정. 상품관리에서 기본 옵션 1개당과 주문 N개 전체량 의미를 구분하고, 수학적으로 중복되는 수량별 이력은 **저장데이터 삭제 없이** 편집표에서만 숨김.
- **R12 인쇄 코드**: `panel.js` 신규 `approvePhysicalPrint()`, `panel.html` 독립 preview dialog + iframe (생성한 동일 HTML을 미리보기 및 네이티브 인쇄 요청에 사용). `printPacking` 자동화/수동 실행과 `reviewPDF` 의 실물 재인쇄는 '이대로 인쇄' 후 네이티브 print 요청, '포장지시 다시 수정' 시 `reviewOrders(true)` + 재계산/재검증 후 새 미리보기, '인쇄 취소' 시 네이티브 인쇄 미호출. 이미 재고 확정된 작업은 기존 PDF의 편집복귀 금지, 출력 전 미리보기 확인은 가능. **Cafe24 원본 자동인쇄는 기존 옵션대로 독립 상위 단계**이므로 이 새 포장지시서 확인창보다 먼저 실행될 수 있음.
- **변경 파일 7개**: `88_PREPARE/extension/panel.js`, `product_manager.js`, `panel.html`, `manifest.json`(0.90.29 R12), `_INSTALLER/install.ps1`(배너 및 결과 R12), `README_FIRST.txt`, `_INSTALLER/integrity.json`. 원본 R11의 나머지 **51개 ZIP raw 엔트리 바이트 동일**, SHIPPING 0.46.3, R11 로젠 수기 분할송장 로직, R10 서버 우선 동기화, 재고 확정/중복 송장 처리/원주문 수집 코드는 변경 없음.
- **정확히 지정한 서버 규칙 정정 완료**: 현재 스토어 3 원본 데이터 revision 298에서 revision 299로 트랜잭션 수정(기존 rev298 history 트리거 저장); `packRules['더팜 쑥쑥 아르기닌 청소년 초등학생 키즈 젤리 스틱 20g 15포 1개']` 의 개당 기본 `3통`→`1통` 확정, `[주문수량=3]` 규칙 `3통` **유지**. 변경하는 동안 만료된 PC lease 확인, 변경 전 값/버전 검사 후 한 키만 수정, 규칙 63건 수 동일, 로젠 송장 저널 155건 동일. 오늘 정상 출력 PDF/주문/송장/재고 이력 수정 없음.
- **배포**: 독립 통합 ZIP 58개 파일 `store_3/88_COMMERCE_UNIFIED_PREPARE09029_SHIPPING0463_R12.zip`, release ID **20**, release_revision=**12**, 540327 bytes, SHA256 **be9d90887ec71049ea3f74d75134d661b460b482e720307f9bd67b6bc66563ff**. R11 ID19/R10 ID18 이하 보존. 대시보드 최신 다운로드에서 배포.
- **정적/모의 검증**: 원본과 변경 ZIP 58개 파일, 중앙디렉터리/Stored CRC32, 바이트 동일한 51개 원본 레코드, 변경 JS 파싱 및 manifest, 업로드 저장 SHA+길이 일치. 실제 R12 ZIP 추출 함수 시나리오: 신규 3개는 전체량 규칙으로, 총 3통→개당 1통, 나눌 수 없는 수량·분수는 자동 분할하지 않음, 기본 최신 규칙이 이전 수량별 예외에 우선, 반대의 경우 예외 보존. 미리보기 버튼을 모킹하여 수정·인쇄·취소 세 분기와 확정 재인쇄 편집 차단, 실제 인쇄 함수 호출 전에 승인 게이트 검증 통과.
- **현장 미검증**: 실제 Windows 통합 ZIP 설치, Chrome R12 리로드, A4 미리보기의 실제 인쇄 페이지 렌더링, 인쇄 전 수정 복귀 및 실물 프린터 출력, PC 간 서버 규칙 동기화, 88커머스 Cafe24/로젠 전체 자동화 회귀 테스트. 현장 확인 전에는 완전 검증이라고 주장하지 않음.

## 2026-12-11 — R13 15분 자동 추적 복구 (재고/주문/인쇄 로직 변경 금지)
- 현장 검증 실패: 18:54:48 수동 조회 뒤 19:34까지 조회 기록 없음, 서버 rev302, 대기15/완료155건, lease 18:57 만료. 사용자가 수동 조회 도중 로젠 탭을 닫았으므로 No tab with id 오류는 당시 수동 조작 가능성. Chrome 타이머 미발화와 서버 연결 선행 실패는 현장 구분 불가.
- R13: tracking.js에 15분 Chrome alarm + 1분 watchdog(예약 누락 복구만, 1분마다 업무 실행하지 않음), 동일 예약 유지, 대기/연결 없을 때 중지, 연결 재등록, 자동/수동 시도·종료·실패 기록 로컬 health, 실시간 Chrome 다음 예약 조회. Native wake 오류가 Chrome alarm을 지우지 않음. 기존 trackTab()의 탭 없을 때 자동 새 창, 기존 송장 검증/중복 방지/SHIPPING 처리 유지. 조회 중 닫힌 탭은 다음 예약에서 재시도.
- shared_writer.js / shared_bridge.js: 만료된 동일 소유자·토큰·revision만 admin RPC commerce_auto_bridge_resume_tracking_r13로 복구(신규 마이그레이션, anon 호출 불가, 관리자 확인, snapshot/revision 불변). 다른 PC의 토큰 자동 탈취 금지, 새 PC는 기존 대시보드의 공통 서버 연결로 명시적 전환. 인증 갱신만으로 기존 PC가 새 작업 토큰을 탈취하지 않도록 분리. 연결 실패 시 같은 토큰은 재시도, 저장 실패는 기존 보호 유지. shared_external.js 상태 조회에 현재 PC alarm/health 전달.
- 대시보드 index.html commit 569bdce79693103983011289cdfb35c3f93e50ce: 최근 자동/수동 조회 시도 및 종료·오류, 다음 실제 Chrome 알람, ON/OFF/예약 여부, Native 오류 표시. 기존 R12 호환. 
- 전체 독립 ZIP 58파일, 변경 9개(tracking.js, shared_writer.js, shared_bridge.js, shared_external.js, manifest.json, panel.html, README_FIRST.txt, installer/install.ps1, integrity.json), 나머지 49개 raw record 원본과 동일. R12의 재고 계산/확정, 포장수량, 인쇄 미리보기, 로젠 수기 송장, SHIPPING 전부 그대로. ZIP server release ID21/revision13, 568612 bytes, SHA256 15c10143c9a46cfaefba894ab2c4d014d218d40c75b343b8ecd9bef9eec83fdb, server journal ID50. R12 ID20 보존.
- 검증: 원본 R12 SHA, 수정 원본 CRC, 변경 JS 4개 구문, 변경 checksum, 전체 ZIP SHA/길이, 무변경 raw records, central 58개, 7개 수정 stored CRC, 모의 테스트 9개(예약 생성·유지·누락 복구·native 실패 독립·연결 해제·재연결·동일 토큰 복구·타 PC 탈취 거부·실패 기록) 통과. RPC SQL 정의/권한 확인. 실제 Chrome 15분 발화/Windows Native host runtime/현장 배송처리 미검증. Chrome 완전 종료 후 Native 권한 오류는 아직 원인 확정 및 현장 해결되지 않음.
- 사용자 테스트: 기존 작업 종료 후 Chrome 닫고 R13 전체 ZIP 설치, 확장 둘 reload, 대시보드 재접속, 이 PC 공통 서버 연결 1회. 15분 자동추적 ON/실제 예약 시각 확인 후 수동 조회 없이 Chrome/PC 켜둠. 재고 자동 차감은 별도 수정으로 분리; 이번에는 운영 주문/재고 데이터 변경 없음.

## 2026-12-12 — R14 기존 PC 설치 CMD 실행 시 Chrome 자동 정상 종료·재시작
- 사용자 현장: R12→R13 설치 로그상 기존 PREPARE/SHIPPING ID 감지, 파일 설치 완료. 실제 확장 변경은 수동 새로고침 후 이루어졌음. 사용자 요청: 매번 수동 새로고침하지 않도록 구현.
- R14 install.ps1: 패키지/기존 설치 검증 후 현 Windows 세션 Chrome 실행 파일 확인, 일반 창 종료 요청(CloseMainWindow) 후 모든 Chrome 프로세스 종료 확인. 45초 이내 정상 종료되지 않으면 파일 교체 전 중단, 강제 종료 없음. Chrome 재개 감지 시 staging 이후 교체 차단. 기존 백업/원자적 교체/무결성/Native 설정/롤백 유지. 정상 설치 후 Chrome 실행 요청, 이전 실행 상태면 --restore-last-session, 대시보드 자동 열기. 신규 또는 미등록 확장은 chrome://extensions 열고 최초 Load unpacked 필요. 기존 확장 ID·프로필 변경/제거 없음. 실행 중 주문·인쇄·편집은 사용자가 먼저 종료해야 함. Chrome 백그라운드 프로세스/종료 확인창 등으로 종료가 안 되면 직접 정상 종료 후 재실행. Chrome 실행 요청과 실제 로드 검증은 별도.
- PREPARE shared_external.js ping 응답에 실제 getManifest().version_name, SHIPPING 관리 API 조회 결과(버전·활성 여부) 추가, status에 versionName 추가. 대시보드 index.html commit 8d61166bb42a8e6b26d931609521ffce379e3665 Vercel 성공: 실제 실행 리비전과 최신 설치본 비교, SHIPPING 활성·중복 여부, 기존 서버/타이머 상태 별도 표기. 서버 연결은 기존 사용자 명시적 연결 유지, 다른 PC 자동 탈취나 주문 자동 실행 금지.
- 전체 독립 ZIP 58파일, 변경 6개(shared_external.js, manifest.json, panel.html, README_FIRST.txt, _INSTALLER/install.ps1, integrity.json), 나머지 52개 raw ZIP record 동일. R13 tracking.js/shared_writer.js/shared_bridge.js, 재고·포장·인쇄·주문·SHIPPING 전부 동일. release ID22/revision14, 574048 bytes, SHA256 ac07258573da9e6a535705424480b14e8a1eeb1c389ede29429f5ecd706c9efa, journal ID51. R13 ID21 보존.
- 검증: 원본 SHA, 변경 CRC 6개, checksum 3개, 전체 ZIP SHA/길이 및 중앙 디렉터리 58개, 원본 52개 raw 동일, PS 설치 순서/강제 종료 금지/롤백 등 정적 검사 8개, 실제 후보 JS ping 정상/오류 모의 테스트, 대시보드 정상·구버전·비활성·중복 판정 테스트. Windows PowerShell 실행/실제 Chrome 정상 종료·재시작·확장 적용/Native/서버 동기화는 현장 미검증. 사용자 테스트: 기존 업무 종료 후 R14 CMD, Chrome 자동 재시작 후 대시보드 실행 중 PREPARE R14와 SHIPPING 활성 확인, 필요한 경우 공통 서버 연결. 수동 확장 새로고침은 정상 기존 설치에서는 불필요하도록 구현했으나 현장 확인 필요.
- 운영 주문·재고·송장 자료 변경 없음. 재고 자동 차감 개선은 여전히 별도 미해결.

## 2026-12-12 — R15 Chrome 종료 폐기, 개별 확장 Reload 자동 요청
- R14 현장 실패: Chrome 창은 정상 닫혔으나 background 프로세스 잔류, 45초 후 FAILED / ROLLED_BACK_OR_UNCHANGED. 파일 교체 이전 중단. 사용자 명시: Chrome 전체 종료 없이 동일 CMD로 신규/기존 PC 설치 및 확장 갱신.
- R15는 R13 설치 스크립트 기반으로 R14 전체 Chrome 종료/재시작 완전 제거. 기존 package 검증, timestamp 백업, 원자적 폴더 교체, 기존 ID 탐색, Native 등록, 롤백 유지. 설치 후 chrome://extensions 열고 표준 Windows UI Automation으로 Document 및 등록된 ID+상품명(정확히 88커머스 송장 자동등록 / 88커머스 송장출력 준비) 카드의 유일한 Reload 버튼을 확인, SHIPPING→PREPARE 순 Invoke. 중복 후보나 ID/버튼 미확인 시 임의 클릭 금지. 강제 종료·좌표·무작위 키·다른 확장 변경·Chrome 설정 변경 없음. 한국어 PowerShell UTF-8 BOM. Chrome 개발자 모드가 이미 Reload 버튼을 노출해야 하며 신규 미등록 확장은 최초 Load unpacked 사용자 승인 필요. 자동 요청 완료와 실제 로드 성공 구분(Desktop report PREPARE_RELOAD/SHIPPING_RELOAD, 실제 R15 대시보드 확인). 최초 등록까지 무인 완료라고 주장하지 않음.
- R14 대시보드 runtime version_name/SHIPPING 활성화 확인 코드 유지, 새 웹 배포 불필요. 기존 명시적 서버 연결 유지, 다른 PC 자동 탈취/주문 자동 실행 금지. 운영 주문·재고·송장 데이터 변경 없음.
- 독립 전체 ZIP 58개, R14 대비 변경 5개(manifest.json, panel.html, README_FIRST.txt, _INSTALLER/install.ps1, integrity.json), 나머지 53개 raw ZIP record 일치. R13 업무/15분 추적/포장/인쇄/재고/SHIPPING 코드 그대로. release ID23/revision15, 576425 bytes, SHA256 80a5f4d1ac264cc49ba6a488026205f0604df7a688fd8f6d40dea3b27f4298f8, journal ID52. R14/13 원본 보존.
- 검증: 원본 hash, 변경 파일 CRC/manifest SHA, ZIP 전체 hash/크기, 58개 central, 원본 53개 raw record 동일, 설치 순서/정확한 ID·이름/단일 후보/Chrome 종료 제거/롤백 등 정적 검사 10개 통과. README 상충하는 구버전 설치 안내 정정 후 최종 ZIP SHA 검증. 실제 Windows PowerShell/UIA/Chrome 버전별 접근성 노출과 Reload 실행은 미검증. 테스트: 기존 업무 종료 후 Chrome 열린 상태로 R15 CMD, 확장 관리 탭에서 두 요청 확인 후 대시보드 실제 R15 확인. UIA 미노출이면 오류 그대로 보고, 수동 예외 또는 최초 등록 외 routine 수동 새로고침 불필요 목표.

## 2026-12-12 — R16 확장 자체 갱신으로 전환 (R14/R15 방식 폐기)
- R15 현장 CMD: 기존 ID 및 파일 설치 정상, PREPARE/SHIPPING 모두 EXACT_RELOAD_BUTTON_NOT_FOUND. UIA의 Chrome 버전/접근성 의존성으로 실패. R14 Chrome 전체 종료와 R15 UI Automation 모두 제거.
- R16: 양쪽 background.js 끝에 동일 독립 local installer reload protocol v1을 추가. 기존 업무 함수 수정 없음. 설치 후 무결성/Native 등록 확인 뒤 각 extension/88_update_request.json에 component, protocol, revision, versionName, 새 GUID nonce를 atomic File.Move/Replace로 기록. Installer revision은 integrity.release_revision에서 읽어 향후 자동 적용, 동일 버전 재설치도 새 nonce, 낮은 기존 리비전으로 다운그레이드 금지. 기존 백업/원자 교체/롤백/ID 보존 유지. Chrome 종료·UI 버튼 자동 클릭·새 권한·외부 명령 endpoint 없음.
- 자체 갱신: 30초 Chrome alarm, 시작/설치 이벤트에서 자기 package marker fetch(no-store), nonce 중복·이전 리비전 거부. 실제 manifest 일치/설치 이벤트 확인 상태와 reload 요청 상태 구분. 실행 중 PREPARE/SHIPPING/linked 예약/추적·열린 확장 작업 패널·공통 서버 미저장 차이 발견 시 보류. 사용자 업무 종료와 확장 작업 패널 닫기는 필요(일반 Chrome 탭 유지). 저장·업무 자동 실행 없음. 구버전 R15 이하 실행 중에는 자체 갱신 코드가 없으므로 최초 R16 정상 Reload 두 개 한 번 필요, 신규 PC 최초 Chrome Load unpacked 승인 필요. R16+ 이후 기존 CMD 설치 신호로 자체 갱신 목표. 공동 서버 세션은 확장 reload 후 명시적 재연결 필요할 수 있음.
- PREPARE shared_external.js ping에 SHIPPING versionName 및 PREPARE localReload health 추가. Dashboard index.html commit 8a960144d7734d520d9579a15a5cf710d8148bd8 Vercel 성공: R16+ 실제 양쪽 리비전 일치·활성 확인, 자체 갱신 상태/target/nonce 앞 8자리 표시. 실제 자동 실행 여부는 동일 R16 재설치 테스트에서 nonce 변경과 active 확인.
- 독립 전체 ZIP 58파일. R15 대비 변경 9개(양쪽 background.js, 양쪽 manifest.json, PREPARE shared_external.js/panel.html, README_FIRST.txt, _INSTALLER/install.ps1, integrity.json); 나머지 49개 raw ZIP record 동일. SHIPPING 업무 버전 0.46.3 그대로, version_name에 R16 추가. R13 자동 추적·기존 재고·포장·인쇄·주문·송장 로직 그대로. 운영 자료 변경 없음. release ID24/revision16, 679561 bytes, SHA256 6c2b3ca7931498f2a943b27b3ef2558910f853a5e2dc3f1cf2bbad895126f49b, journal ID53. 기존 원본 보존.
- 검증: 변경 CRC 9, checksum 6, 전체 SHA/크기, 58 central, 49개 raw 동일, JS 3개 구문, updater 모의 8개(중복/실제 manifest ack/active 보류·재개/구버전/최초 등록/동일 버전 nonce/작업창/미저장), installer 정적 10개, 대시보드 모의 3개. Linux Chromium 실제 확장 테스트는 ERR_BLOCKED_BY_ADMINISTRATOR 정책으로 차단, 우회하지 않음. 실제 Windows PowerShell, Chrome file fetch/alarm/reload/재연결 미검증. R16을 처음 한 번 적용하고 R16 동일 CMD 다시 실행(업무 없음)하여 현장 검증. 자동 갱신 성공 전이라고 명시, 무인 신규 최초 설치를 주장하지 않음.

## 2026-12-12 — R17 다운로드 직접 압축 해제 및 동일 CMD 반복 실행
- R16 현장: 최초 수동 Reload 이후 같은 CMD 재실행 시 FAILED: Package file hash mismatch: 88_PREPARE/native/host.json. 원본 ZIP SHA 및 원본 host.json SHA c5807c7357a96e10b854dac10aae51092d17d912d083ae17ecec7410213abd0f 정상. native/setup.ps1가 현재 PC 경로/ID에 맞게 설치 대상 host.json을 다시 작성하는 구조. 사용자는 기존부터 다운로드 폴더 바로 아래에 ZIP명으로 폴더 생성 없이 압축 해제해 왔으며 이 방식을 유지하도록 명시.
- R17 install.ps1: source root와 실제 Downloads 절대경로를 대소문자 무시 비교. DIRECT_DOWNLOADS인 경우만 mutable host.json을 원본 입력으로 소비하지 않고, 검증된 R16 원본 bytes를 내장한 base64 템플릿을 SHA256 검증 후 stage host.json으로 복원. 나머지 모든 원본 파일은 엄격한 해시 검증 유지. 별도 압축 폴더에서는 host.json도 기존대로 원본 해시 검사. stage 전체 검증 및 설치 직후 Native 설정 전 전체 검증 유지. 기존 setup.ps1로 PC별 host 재생성 후 name/type/path/allowed_origins/registry 검증. host.json만 설치 후 가변 파일로 처리. 다른 해시/보안 정책 변경 없음. 실제 다운로드 폴더에 바로 풀거나 하위 폴더에 풀기, 신규/기존/부분/동일 CMD 반복 설치 지원.
- 보고서 SOURCE_LAYOUT=DIRECT_DOWNLOADS 또는 SEPARATE_PACKAGE_FOLDER, NATIVE_TEMPLATE_USED, BACKUP_SCOPE 추가. 직접 풀기 시 CMD 이전에 이미 덮어쓴 예전 파일은 복원 불가하므로 AS_FOUND_AFTER_EXTRACTION 명시; Chrome 프로필/저장자료 그대로. R16 자체갱신 코드/업무/재고/포장/인쇄/주문/SHIPPING 로직 변경 없음. 양쪽 manifest version_name 및 PREPARE 화면 R17, integrity.release_revision=17. 설치 신호 기존 방식. 대시보드 R16+ 동적 리비전 확인 코드 유지, 신규 웹 배포 불필요. 운영 데이터 변경 없음.
- 독립 전체 ZIP 58개, R16 대비 6개 변경(양쪽 manifest, PREPARE panel.html, README, installer/install.ps1, integrity), 나머지 52개 raw ZIP record 원본 일치. release ID25/revision17, 683558 bytes, SHA256 331392daa55e0fb2e3aa8a4199d4ef7a69cabe87d24bbd76bcab6a9a681a8138, journal ID54. R16 원본 보존.
- 검증: ZIP SHA/크기/central58, 변경 CRC6, 3개 변경 manifest/panel SHA와 embedded host template SHA, 52개 raw 동일, 모델 시나리오 6개(동일경로 가변/누락 host 허용 후 복원, 다른 파일 불일치 거부, 별도경로 host 불일치 거부, 별도 정상, template 불일치 거부), installer 정적 13개. 실제 Windows PowerShell/Chrome 설치 및 자체 갱신 미검증. 사용자 기존 방식대로 Downloads에 바로 압축 해제하고 덮어쓰기 후 CMD, SOURCE LAYOUT 및 REQUEST_WRITTEN, 대시보드 실제 양쪽 R17 확인. 동일 CMD 재실행 테스트로 오류 재발/자체 갱신 검증. 이후 통합 배포도 이 직접 압축 해제 호환 유지.

## 2026-12-12 — R18 인쇄 미리보기·단계 전환 및 PREPARE 직접 실행
- 사용자 R17 PREPARE 실제 화면 확인. 미리보기 좌측 지시서 대비 창 과대, 버튼은 지시서 바로 아래 배치 요청. 자동화 중 대시보드 버튼으로 이미 열려 있는 PREPARE 탭 또는 Cafe24 탭 활성화 시 갑자기 진행되는 체감 보고. PREPARE 자체 전체 자동 실행도 가능해야 하며 기존 대시보드 전체/추가 자동 실행 유지 요청.
- 서버 rev322(21:20:42 KST) 기록: cafe 21:13:45.667~21:14:11.414, download 21:15:01.054~21:15:01.454, requestExport 21:15:25.097~21:15:26.506, newExport 21:15:26.516~21:15:44.321, logen 21:19:19.078~21:19:39.511, audit 15.8초, upload 2.4초, send 2.6초. cafe→download 약50초, download→requestExport 약24초 간격 확인. 브라우저 스케줄링/서버/사용자 개입별 정확한 원인 구분 미확정.
- R18 panel.html 미리보기 width min(190mm+54px,96vw), 실제 A4 콘텐츠 폭에 맞춤, 높이 제한/세로 스크롤, 3버튼 중앙에 문서 바로 아래. 기존 iframe srcdoc, 출력 HTML, 승인/수정/취소 의미 그대로. panel.js 인쇄 단계 실제 PREPARE 탭 포커스 복귀, XLSX 저장 완료는 downloads.onChanged 및 최초 즉시 조회, 45초 timeout/실패 처리. 기존 중복 1.5초 대기 제거(⑤ 기존 팝업 실제 로딩 확인 유지). background.js 명시적 runStep 완료 시 요청한 정확한 PREPARE tabId 활성화 후 응답, Cafe24 다운로드/인쇄 전 활성화 순서 변경, 단계 기록 finishedAt/replyAt/panelReturn 추가. 자동 추적은 포커스 변경 대상 아님. 실제 지연 개선 현장 확인 필요.
- PREPARE 직접 전체/추가 실행 버튼 runDirectR18: 기존 유효 인증 세션 재사용; 인증 없거나 실패 시 5분 만료 nonce+원래 panelId 기록 후 정확한 dashboard HTTPS URL의 prepConnectR18 인증 경로 열기, 현재 최고관리자+자동 인식된 PREPARE ID 일치 확인, 확장 external handler에서 origin/nonce/expiry/URL/id/원래 panel 및 서버 commerce_auto_bridge_status 관리자 검증. 기존 session 저장만, 새 권한/비밀번호/영구 토큰 저장 없음. 완료 후 원래 탭 복귀, 기존 sharedBoot/runAll gate. 로그인 만료 시 정상 로그인 필요. Dashboard launch 기존 PREPARE 먼저 활성화 후 실행 요청, 중복 explicit wake 제거, 부트 중이면 기다림. 기존 대시보드 버튼 유지. 같은 패널 직접/대시보드 중복 요청 차단. 자동화 중 추가 명령으로 인쇄·전송 재실행하지 않음. Dashboard index.html commit 0cf94eb38b525930984447c3e8a162b5ad632ac3 Vercel 성공.
- R17 직접 Downloads/동일 CMD 및 R16 updater 변경 없음. 기존 인쇄 문서/주문 대조/재고 계산/SHIPPING 업무/자동추적 그대로, 운영 데이터 변경 없음. 58개 전체 ZIP, 변경 8개(PREPARE background.js,panel.js,panel.html,shared_external.js, 양쪽 manifest,README,integrity), 50개 raw 동일. release ID26/revision18, 691071 bytes, SHA256 b869df7109d4c2be716fc0b0d15216be493339ae5625cd02a13630bf6a5442f8, journal ID55. R17 원본 보존.
- 검증: ZIP SHA/길이/central58, 8개 CRC, 6개 manifest/JS/HTML SHA, JS 구문 3개, 포커스 mock 2개, 다운로드 mock 4개, 인증·기존 실행 경로 정적 10개, Vercel success. 실제 Windows/Chrome 미리보기 화면, 자동화 전환 성능, nonce 인증 연결, R18 양쪽 자체 reload 미검증. 실제 주문 실행 중 재설치 금지. 다음 테스트는 설치 후 양쪽 R18 확인, PREPARE 직접 전체 실행 또는 대시보드 실행 중 하나씩 실제 주문 있는 날 사용, 동일 주문 재전송 금지.


## 2026-12-12 21:40 KST — 다음 현장 테스트 조건 및 새 채팅 인수인계
- 사용자는 오늘 저녁에 이미 들어온 주문을 직접 집계했다고 명시. 2026-12-13(일) 신규 추가 주문 수집 및 로젠 자동등록을 R18로 확인 예정. 일요일 택배 실제 출하는 없음. 등록 테스트와 실물 출고/송장 출력완료는 구분. 이미 집계한 주문을 재전송·중복 인쇄·중복 차감하지 않는다. 실제 로젠 등록 여부/주문번호 대조 후 신규만 전송하며 불확실하면 중단.
- 다음 채팅 기준은 서버 최신 R18 ID26, 직전 R17 ID25. R17 직접 다운로드 폴더 설치 성공 로그와 PREPARE R17 화면 확인, 양쪽 자체 reload 경로/SHIPPING R17 및 R18 실제 설치·자동화 성공은 아직 별도 확인 필요. PREPARE 직접 전체 실행과 대시보드 전체/추가 실행 모두 유지. 신규 테스트 결과를 먼저 받고 필요한 범위만 수정. 재고 자동 반영 및 실물별 공통 최소 결제단위 미해결은 별도 보존. 오늘은 추가 기능 수정 또는 발행하지 않음.


## 2026-12-13 — R19 실제 버전 상승 / 현장 지연 및 미리보기 수정
- R18 실제 현장 보고: 자동갱신 실패 후 수동 갱신, 시작 시 Cafe24 진입 지연, 추가 1건 인쇄 미리보기 백지(실제 인쇄 정상). 서버 기록상 전날 19건 + 당일 8건 + 추가 1건 전송 완료. 8건/1건 자동 단계 약 94.8/96.6초. 기존 중복방지와 실제 로젠 대조는 변경 금지.
- 사용자 신규 승인: 실제 manifest 숫자 증가, 속도/미리보기/자동갱신 보완; 다른 PC에서 현장 재시험 예정. PREPARE 0.90.32 R19, SHIPPING 0.46.4 R19. 철회된 0.90.30/31 기능은 복구하지 않음. R18 ID26 및 기존 원본 보존.
- 원본 ID26 SHA/크기 확인 후 수정. PREPARE panel.js: fresh iframe, sandbox scripts disabled, DOM 내용/토큰/표/레이아웃 확인 후 인쇄 승인, 재시도·취소·수정 경로; 실제 출력 HTML은 기존 그대로. 기존 로그인 세션/인증된 대시보드 재사용, nonce fallback, 중복 부트 감소 및 시작 타임라인 로컬 기록. background.js: 로그인 초기 고정 대기/검사 간격, Cafe24 광고 탐색 대기 단축, 기존 최종 입력값 검증/실제 주문 대조 유지. 양쪽 background: 닫힌 탭 발생 시 안전 조건으로 자체 갱신 재확인. PREPARE 새 dashboard_direct_r19.js 및 index.html 메시지 경로는 기존 nonce/원래 panel/admin/정확한 origin 및 ID 검증 유지. 새 브라우저 권한 없음.
- 배포 dashboard commit 5ae9f7e8d2988afd02a04d71c8314a4aecdddd30 Vercel success. 설치 ZIP 59개, R18 기존 파일 50개 동일, 9개 변경/추가 CRC 검증, 체크섬 변경 7개, integrity 55개, JS 구문 검사 및 미리보기 mock 15개 확인. 새 릴리스 ID27 / revision19 / journal56, `store_3/88_COMMERCE_UNIFIED_PREPARE09032_SHIPPING0464_R19.zip`, 697531 bytes, SHA256 374a691d263fe8fc8d2b202cb07e4edc70da911832cfa1980300ba69130b8812. 서버 최신 등록 및 payload SHA/크기 재조회 일치. 대시보드 다운로드 경로 유지.
- 실제 Windows/Chrome 갱신, 실물 미리보기, 체감 속도, 주문 실행 미검증. R18 기존 updater가 자동 실행되지 않으면 R19 수동 새로고침 1회 필요할 수 있음. 열린 작업 패널 또는 미저장 데이터 보호 보류는 유지. 로젠 삭제 후 재시험은 사용자 직접 수행하며 운영 데이터/주문/재고/이력 수정 없음. 서버 자료 확인과 실제 버전 확인 후 실행. 이전 준비 완료 주문 중복 인쇄/차감하지 않음. 15분 추적 및 재고 자동 반영 등 미해결 사항은 별도 유지.


## 2026-12-14 — R20 PREPARE 응답없음·반복 계산 및 15분 Windows 콘솔 개선
- R19 현장 영상 473.73초, PREPARE 전환 직후 약 50초 이상 지연; 영상 4:15 Chrome '응답 없는 페이지' 팝업, 제목 V0.89 구표기, 5:40 최종 미리보기 정상 표시 확인. 서버 이력: 기존 28건/신규 13건 로젠 전송 완료, cafe 13.95초, download 0.34초, requestExport 3.03초, newExport 20.50초, logen 10.81초, audit 27.67초, upload 2.60초, send 2.50초. R18보다 사이트 로그인/진입은 개선; PREPARE main-thread 계산 부하와 중복 startup 확인 필요. 공통 snapshot 49개 상품 설정, 73 포장 규칙, 36 실재고 항목.
- R20 prepare_list.js 기존 raw/base/config/summary 업무 함수를 보존하고 동일 settings의 동기 read-only scope 내에서만 memoization. 반환 복제, scope 종료/설정 변경 후 캐시 폐기. panel.js init coalescing, 초기 숨은 상품·재고·복구 화면 렌더 생략, 실제 탭 열 때 생성, startup loadInventory(false), renderPreview/inventoryGroups/prepInputs/recalcReviewPlan 및 확인/분류 저장 경로에서 동기 scope 재사용. 최소단위 전파는 동일 실물 그룹 키(type/key/variant) 계산 완료 후 같은 기존 전파를 적용. 저장·동기화·서버 lease 확인 유지. product_manager.js hidden pane queueBuild 방지. R19 미리보기 함수 바이트 동일. panel title actual manifest/15분 안내 표시 수정. Dashboard R20 exact version은 launch 단일 요청, PREPARE sharedBoot/renew/flush 기존 보호 확인 유지, R19 이하 기존 connect/status/launch 유지.
- Native tracking: 기존 15분 Windows task의 powershell.exe -WindowStyle Hidden은 콘솔 flash 가능. 기존 user/SID/extension ID/경로/인자와 정확히 일치하는 task만 action을 wscript.exe GUI JScript wrapper로 migration, trigger/principal/settings 유지. Installer에 TRACKING WINDOWLESS 결과. Wrapper는 기존 tracking-wake.ps1만 검증된 ID로 숨김 모드 0 및 wait=true 실행, exit code 전달. Windows Script Host/JScript 사용 가능해야 함; 정책 비활성화 시 우회하지 않음. Chrome 15분 alarm/자동 추적/기존 wake 동작 유지; Windows task 등록 native 호출 매 주기 반복하지 않고 PC별 성공 상태 6시간 재확인, 활성 상태 변경·실패 시 재시도. 실제 Windows 콘솔 여부 및 task 동작은 현장 검증 필요. 첫 설정/상태 변경 시 Native host 호출은 별도.
- 최종 통합 ZIP R20 PREPARE 0.90.33 / SHIPPING 0.46.5 (SHIPPING 업무 파일 미변경, 실제 숫자만 증가), release ID28 / revision20 / journal57, `store_3/88_COMMERCE_UNIFIED_PREPARE09033_SHIPPING0465_R20.zip`, 708021 bytes, SHA256 669d77f245a9e1eee60d364d337686115aa0597b02fa93f73a7a117f80b5963b. R19 ID27 보존. 최종 registry SHA/size 일치. Dashboard commit b0d2c46da1735634819248faf4f3f72bf2036ae5 Vercel success. 60개 ZIP CRC, 56개 전체 install manifest SHA, 30 JS syntax, R19 대비 48개 파일 byte-identical/12개 변경·추가. 49개 실제 상품 config 값 일치; 단일 계산 벤치 2055ms→16ms (V8, 실제 UI 전체 속도 보장 아님); 41행 상품·수량 기반 동일 입력 summary 일치, minimum propagation 모형, cache 결과 변형 격리 및 scope 변경 테스트, GUI wrapper COM mock 성공. Native Windows/Chrome/실제 주문 처리 미검증. 운영 주문·재고·송장 이력 변경 없음. R20 미발행 초기 0.46.4 후보는 최신 release에 등록하지 않음.
- 다음 실PC: 이전 작업 저장/종료 후 대시보드 새로고침, 전체 ZIP CMD, 실제 양쪽 버전 확인. Dashboard 전체 자동 실행에서 PREPARE→Cafe24 시간, 화면 응답없음 재발, 상품 분류→재고 팝업 반응, 미리보기, 로젠 실제 대조, 중복 인쇄·재고 차감 방지, 15분 추적 lastCheck 및 검정창 여부 확인. 기존 자동 reload는 R19 기준 안전 보류 유지, 필요시 수동 새로고침. 현장 성공으로 주장하지 않음.


## 2026-12-14 — 숫자 버전 0.90.35 / 0.46.7 실재고 직접 수정 속도
- 직전 서버 ID29 PREPARE 0.90.34 / SHIPPING 0.46.6 (내부 revision21), journal59, SHA abb7d705a1d1c5e982bf8e595fbff7995871163fdc5aadd69d269a8f89d0727d. 사용자 0.90.34 체감 속도 크게 개선 및 Windows 사용자 전환 잠금 후 실제 배송처리 성공 보고. 다른 PC/자동갱신/검정창 여부는 각각 확인 필요. 이 결과는 사용자 보고 기준.
- 17:13 화면 '저장 중…' 지연: 로얄 파워 비타 1BOX→0BOX 기록 at 17:13:49.948 KST, shared revision399 17:13:56.738 KST; 서버 0BOX 확인. 약 6.79초 차이는 로컬 수정 기록~서버 갱신 간격이지 전체 클릭~완료 측정 아님. snapshot 약 3.09MB. 서버 전체 동기화 시간은 이 수정 대상 아님.
- 원인: queuePhysicalCount가 managementInventoryGroups()를 저장 전후 호출해 전체 managementInventoryCatalogue를 2회 계산. 상품 화면 build는 R20 cache scope였지만 직접 저장 경로는 scope 밖. management_inventory.js의 기존 catalogue 본체를 별도 함수로 보존하고 전체 읽기 작업만 기존 prepWithConfigCache(prepSettings,...)로 감쌈. 캐시 각 동기 호출에만 유효, 수량 수정 이후 다시 계산. product_manager.js/panel.js 현장 저장 문구 PC 저장 완료로 변경, 실제 서버 확인은 기존 공통 서버 연결 상태 별도. 기존 저장 전후 검증/수량·단위·이력/작업 잠금/동기화/출력·추적 그대로. 양쪽 실제 manifest 숫자만 변경, SHIPPING 업무 코드 그대로.
- 실서버 설정49, 규칙73, 재고36, 주문상품43행을 이용한 독립 V8 catalogue 계산 4692ms→47ms, 전체 map 및 상품별 결과 동일, 재고 변경 후 동일 재계산 확인. 벤치의 주문 제외/보류 및 override는 모형 빈 상태이며 실제 Windows 전체 저장 시간 보장하지 않음. ZIP 60개 CRC 및 51개 원본 byte 일치, 변경 체크섬7, 변경 JS 구문 통과. 원본 ID29 보존.
- 최신 ID30 / 내부 revision22 / journal60, `store_3/88_COMMERCE_UNIFIED_PREPARE09035_SHIPPING0467_R22.zip`, 771915 bytes, SHA256 4096e70072691f29a271b42ddfce0505a0f6d5e06de26598b930e2f46ef360bb. Dashboard commit e66a6fefa34ff1756b9f39691fd33409c26c9103 Vercel success. 사용자 화면은 R 접미사 없이 숫자만. 운영 자료 직접 수정 없음. 이전 배송/추적/자동갱신 경로 원본 유지. 실PC 연속 입력 속도 및 공통 서버 저장 확인 필요.


## 2026-12-14 — 설치 확인 페이지 응답 개선 (웹 전용)
- 사용자 최신 ZIP 적용 중 확인 페이지가 오래 표시되며 Chrome 확장 수동 새로고침 후 변경 적용 보고. 직전 PC 실행 버전과 CMD nonce proof 결과 미확인. 자동 갱신 성공으로 기록하지 않음.
- ID30 R22 설치 ZIP의 install.ps1, PREPARE/SHIPPING background.js 및 shared_external.js 실제 내용을 조회. CMD 최종 nonce proof 최대 65초 대기, 기존 helper ping→probe 순차 수행 및 매회 1.5초 고정 대기 확인. 확장 자체는 작업/미저장/서버 불일치 보호 및 SHIPPING 실제 응답 검증 유지.
- prep-connect.html만 변경: ping/probe 병렬 호출, 초기 350ms 간격 후 1.5초/보호 보류 2.5초 간격, 현재/목표 버전과 경과 및 보류 사유 표시, PREPARE 현재 nonce active와 양쪽 표시 버전 일치시에만 helper 종료, CMD 실제 proof는 그대로 별도 확인. 60초 helper deadline, CMD 65초 기존 그대로. 직접 인증 구간 원문 동일. JS 구문 및 모의 성공/구버전→성공/이전 nonce/보류 검증. 실제 Windows 자동 reload 및 속도 미검증. 기존 ID30 ZIP과 운영 데이터 유지; 신규 ZIP 발행 없음. 웹 commit 61d01c32b0de581e911593145b89bbfeae5f29ff.


## 2026-12-15 — 전체 프로젝트 인수인계 범위 재확정 및 재고 확정 누락 조사 (미해결)
- 사용자 화면: 경옥 프리미엄골드 실재고 998 BOX, 예상잔여 986 BOX, 준비량 0. Supabase read-only shared rev399: 실제 stocks qty998, last adjustment 재고 확정 2026-12-09 13:37:45 KST. latest review 2026-12-14 12:30:49 KST stock998/left986/bring0; inventory history 5건, 마지막 확정 12/9. 986을 실제 재고로 확정할 근거는 아직 없음. 이후 확정 누락 조사 필요. 모든 제품 공통 경로에서 작업 확정 시 해당 주문만 한 번 반영, 다음 작업 기준 갱신, 수동 수정 우선, 미출고/보류/취소 및 중복 차감 방지. 기존 재고 강제 변경 금지.
- 사용자 재확정: 기존 자료 없는 새 채팅도 전체 88 프로젝트(직원·스케줄·급여·근로시간·연차·문서·권한·홈쇼핑·커머스 전체) 이어갈 수 있어야 함. 기존 index.html export는 store3 master/journal만 조회하고 배송자동화 전용 시작문구. Supabase master full_project_handoff_scope rev1 추가 및 AGENTS.md 규칙 추가(commit f3f33e50d0d460b2cc15e64194feda5fbe4959e4). 기존 기록 보존. 과거 전 영역 기록 백필 및 전체 export 개선은 미완료; 완전한 인수인계라고 표시 금지.
- 운영 재고·주문·스케줄·급여 데이터 및 설치본 변경 없음. ID30 R22 PREPARE 0.90.35 / SHIPPING 0.46.7 유지. 소스 원인 수정, 통합 ZIP, 실제 Windows 검증은 미실시.


## 2026-12-15 — 약국 업장메모 월별 조회
- 2026-12-15 사용자 요청: 약국 업장메모를 삭제하지 않고 월별 기록으로 조회. index.html 웹 버전 2026.12.15_1, commit f54f71c446b4b97f11a3c596e56f67b9ba4bdf08, Vercel success. 한국시간 작성일 기준 이번 달/이전·다음 달/직접 선택/전체 기간 조회, 서버 기간 필터 후 200건 단위 전체 읽기, 조회 건수, 기존 업장·방향·확인 상태 필터 유지. 알림에서 메모함 열면 해당 작성 월 표시. 기존 RLS 및 메모 발송/수정/확인/삭제 권한 유지, 기존 데이터/DB 구조/배송 설치본 변경 없음. 서버 월별 집계 11월 14건, 12월 10건. 인라인 JS 32개 파싱 및 월 경계·연도 전환·기간 필터 등 검사 10개 통과. 실제 관리자/일반 계정 브라우저 UI 확인은 미실시. 기존 재고 자동 확정 및 전체 인수인계 생성 개선은 별도 미완료.


## 2026-12-15 — 전체 88 대시보드 분석 및 통합 인수인계 ZIP
- 2026-12-15 사용자 요청: 현재 전체 대시보드 분석 및 다운로드 파일 하나로 새 채팅 작업 재개. 웹 2026.12.15_2 commit c1f9387aa93344647ebe600120089ff3b623be7c Vercel success. 전체 12개 페이지, 이전 소스 19,565줄/1,387 함수 선언 정적 색인; 업무별 가이드, DB 컬럼/RLS/RPC/Storage, Edge 버전, 확보된 9/3·11/20 과거 인수인계 원문을 Supabase master에 보존. 기존 5개 기준 문서 유지, 신규 5개 추가로 10개. export 기존 .md→88_Project_Latest_Handoff.zip: READ_FIRST/통합 MD/현재 static index와 prep-connect 소스(.txt)/동적 함수 색인/전체 master, journal, master history, release registry/최신 설치 ZIP과 접근 가능한 직전·안정 원본/각 파일 SHA-256 manifest. 최신 필수 문서·소스·설치본 누락 및 생성 중 버전 변경 시 중단; 과거 패키지 누락은 경고. 관리자 권한 유지, 실제 직원/고객/급여 원본 및 비밀키 복제 금지. ZIP 발행/운영 DB 스키마/업무 데이터 변경 없음, PREPARE 0.90.35 SHIPPING 0.46.7 #30 유지. 검증: 인라인 JS 32개 파싱, 정적/함수 12개, ZIP 생성 모의 13개(최신 필수, 과거 누락 경고, 권한/버전 불일치 차단), 서버 #7/#29/#30 실제 decoded 크기·SHA 일치, helper HTML 확인, Vercel 성공. 실제 관리자 브라우저 ZIP 생성/새 채팅 독립 재개 검증 미실시. 과거 모든 ChatGPT 채팅/첨부 원문 및 전체 GitHub 커밋/실시간 SQL·Edge 본문 자동 수집 아님. 이전 채팅 영구삭제는 실제 검증 전 권장하지 않음. 12/15 재고 공통 차감 문제 별도 미완료.


## 2026-12-15 — 공통 신규 상품 자동 묶기 R23
- 2026-12-15 사용자 명시 수정 요청: 대마종자유 90C 신규 판매명 분리 오류 및 공통 자동 묶기 보완. 오늘 포장지시는 사용자가 직접 수정하므로 주문·포장·송장·실재고·설정 DB 변경/자동 재실행 없음. 기준 #30 PREPARE 0.90.35 / SHIPPING 0.46.7 R22 원본 보존. 실제 prepare_list.js 기존 prepKnown 및 prepConfigBaseR20Original 경로 확인: 긴 명칭 접두부와 동일 물리규격 조건이 신규 90C/일반 옵션에 적용되지 않음. V0.90.36의 prepHempIdentity는 확인된 플래티넘파이토 대마종자유 1100/90C/90캡슐/90정만 공통 key=플래티넘파이토 대마종자유 1100, variant=90정, 2통/BOX로 연결. 모델번호 1100을 수량으로 읽지 않음. 60C·혼합규격·다른맛 제외. 공통 generic alias는 일반 판매 옵션에 한하여 제목의 단일 명시 규격, 동일 정규화 이름(허용된 광고 접미사만 제거), 유일한 기존 확정 물리규격, 분류/단위/BOX수/최소단위 충돌 없음에서만 연결. 기존 option packing rules, 공통 minimum 1BOX, 수동 실재고·송장 중복 보호 유지. 대마 3판매명 동일 key/variant/boxCount/minimum 및 신규 단품 need 1/2, 반대 규격/맛/BOX충돌 포함 실제 소스 14개 모의검사 통과. ZIP 60개, 변경5개 prepare_list.js/manifest.json/panel.html/README_FIRST.txt/integrity.json, 나머지55 raw local entry 원본 동일, 변경 체크섬 및 양쪽 manifest/서버 SHA/크기 확인, 내부 checksums56. #31 R23 PREPARE 0.90.36 / SHIPPING 0.46.7, 88_COMMERCE_UNIFIED_PREPARE09036_SHIPPING0467_R23.zip, 775364 bytes, SHA256 b30c1c3a269ad4d74c4d3d1db842dde2a741a63a40db0deaeeeb7bcf9de74d03, 서버 private payload+release 등록, 기존 인증 fallback으로 대시보드 최신 다운로드 선택. 실제 브라우저 다운로드·Windows 설치·실제 공통 재고 화면/준비량 확인은 아직 미실시. 전체 실재고 자동 확정 누락 문제는 별도 미해결.


## 2026-12-15 — 전량 챙김 완료 연동 실재고 자동 확정 R24
- 2026-12-15 사용자 확정: 오늘 작업 마친 뒤 모든 실재고를 본인이 직접 수정해 새로운 기준으로 사용. 자동 확정 로직은 미리 수정. 12/15 및 이전 작업 재고 자동 차감 대상에서 제외(과거 재차감 방지); 12/16부터 새 작업 전량 실제 챙김 완료 확인 동작에서 저장된 작업별 기준 실재고+실제 준비량-포장 필요량=예상잔여 검증 후 실재고 자동 반영. 기존 물품 챙김 완료와 별도 재고 확정이 분리돼 history 마지막 12/9 이후 미갱신 원인. R24는 기존 picked 완료 UI 전체 선택/해제 추가, 전량 실제 준비 완료 확인 시 재고/확정 주문 이력/챙김 기록/동결 출력 원본을 로컬 단일 저장으로 함께 기록, 기존 공유 동기화 사용. 서버 동기화 실패는 재확정 금지 및 동기화 확인 메시지. 기존 송장/인쇄/보류/기록 중복 로직 유지. 이전/부분 준비/재고관리 미사용 및 이전 부분 챙김은 자동 차감 제외, 실재고 수동 확인; 이전 확정 주문/복구 계산/다른 창 수정/수동재고 변경/품절·보류/규격·수량 불일치 차단. 전체 준비 확인을 클릭해야 하며 인쇄 또는 로젠 서버전송만으로 실제 준비 완료를 가정하지 않음. 부분 완료 자동차감 및 SHIPPING 배경 처리만으로 자동확정은 이번 구현 범위 아님. 서버 업무 데이터·주문·재고 직접 변경 없음. #31 R23 자동 그룹 보완 그대로 유지. #32 R24 PREPARE 0.90.37 / SHIPPING 0.46.7, 88_COMMERCE_UNIFIED_PREPARE09037_SHIPPING0467_R24.zip, 783353 bytes, SHA256 d726d3df33c4cccd0dc4f717d320003a636237a3784223a26a678931e0f55948. 원본 #31 보존; ZIP 60 entries 중 5 변경(panel.js/manifest.json/panel.html/README_FIRST.txt/integrity.json), 55개 raw local entries 동일, manifest checksums 56, 새 panel.js 전체 JS 파싱 및 CRC, 새 해시/버전 검증. 16개 모의 계산 및 상태 테스트 통과(998-2.5=995.5, 1/2-1/2=0, 준비 추가, 수동 수정/중복/과거/부분/충돌 보호). 실제 사용자 PC 설치/전량 준비 완료/서버 동기화 및 다음 작업 기준 검증 미실시. 현장 확인 필요.


## 2026-12-15 — 상품군 및 복합규격 공통재고 R25
- 2026-12-15 사용자: 신규 주문 옵션이 달라도 동일 상품군 하나로 묶는 수정본 요청, 오늘 송장 정상 입력 확인. 서버 rev435 15:55:10, 오늘 출력완료24건, 누적237, pending0/blocked0, 상품설정50/실재고37. R25는 #32 R24 기준 prepare_list.js 및 product_manager.js 수정. prepFamilyCoreV25는 제조사/모델명/내부 상품명 보존, 말미 규격/수량/제한된 광고 문구 정규화하여 상위 family 표시 통합, 서로 다른 실물 규격은 별도 하위 재고. prepPpaIdentityV25는 사용자 확인된 비타민하우스 빼빼다이어트 파인애플맛 5g×14포/5g 14개/구 재고 규격 5g / 파인애플을 동일 key 빼빼다이어트 파인애플맛, variant 5g 14포 / 파인애플맛, 단위 통, 최소 결제1통으로 연결, 28포/10g/다른맛 제외. prepSafeCompoundAliasV25는 일반 옵션의 제목에 명시된 복합규격과 기존 옵션/상품명/규격의 증거 일치, 이름 일치, 유일한 기존 물리그룹 및 분류/최소단위/BOX구성/단위 충돌 없음일 때만 연결; 불확실 상품 무조건 병합 금지. 기존 재고 스냅샷 합산하지 않는 보호 및 충돌 수동확인 유지. 기존 대마종자유/실재고 R24 로직 및 배송 코드 유지. 실제 수정된 JS 전체 구문 통과, 20개 모의 검사(두 빼빼 판매명 1통씩 주문 합계2통 단일 그룹, 이전/신규 재고명 매칭, 복합규격 및 다른맛/용량/브랜드 분리, 대마종자유 기존 유지), ZIP 60개 중 6개 변경(prepare_list.js/product_manager.js/manifest.json/panel.html/README_FIRST.txt/integrity.json), 54개 raw 원본 동일, 내부 변경 해시/버전 및 전체 SHA 검증. #33 R25 PREPARE 0.90.38 / SHIPPING 0.46.7, 88_COMMERCE_UNIFIED_PREPARE09038_SHIPPING0467_R25.zip, 787216 bytes SHA256 d4e0ec5ab25ccbe7c38986e007b3b35dd7d93276f9201475fab28797b79dc568. 오늘 재고/주문/송장 기록 직접 수정 없음. 실제 PC 설치, 전 상품군 실제 화면 및 신규 주문 실재고 계산 검증 미실시; 모든 상품명 변형의 완전 자동 식별을 보장하지 않음. 충돌은 최신 실사값 확인 후 입력, 이전 기록 합산 금지.


## 2026-12-15 — 저장 완료 작업창 자동 갱신 R26
- 2026-12-15 사용자 사진: R25 설치 파일 정상, 실제 PREPARE 0.90.37 유지, 열린 확장 작업창 보호 약60초 후 실패, 수동 reload 후 0.90.38 성공. R26 #34 PREPARE 0.90.39 SHIPPING 0.46.7, 789295 bytes, SHA256 6e54467f4c2c0afd9091cac98c830f24270a1800f789e70b944a4bbb9da7e038. panel.js/product_manager.js: 상품관리 입력의 영구 dirty 플래그 대신 실제 미저장 draft, pending stock writes, 입력값 vs 저장값 검사; 자동화/상품관리 화면에서 저장된 주문 snapshot과 현재 rows/base/path/overrides/sold/exclusions/additional 일치 및 기존 공통 서버·작업·포커스·모달 보호 시에만 reload consent. 다른 화면 입력/미확인 작업 보호 유지. 기존 runtime 0.90.38에서 최초 적용 시 작업창 닫기 또는 수동 reload 필요할 수 있음. 확인 페이지 수정은 이전 차단으로 미배포, 60~65초 타임아웃 및 SHIPPING 코드 그대로. 10개 사전 및 12개 staged 상태/스냅샷 모의검사, 54개 원본 ZIP entry 동일/6개 변경 및 체크섬/manifest 확인. 실제 Chrome 자동 갱신 속도/동작 현장 미검증. 오늘 운영 데이터 변경 없음. 다음 업데이트에서 저장 완료된 열린 상품관리 창 자동 갱신 검증 필요.


## 2026-12-15 — 새 채팅 연결 확인 및 실제 버전 표기 통일
- 2026-12-15 사용자 재확정: 새 채팅에서도 전체 프로젝트 직접 작업, 연결 도구 확인 후 실제 서버/GitHub 조회·수정, 접근 불가시 실제 연결 조치만 안내. ZIP 자체가 권한을 부여하지 않으며 우회/비밀키 금지. 사용자용 최신 버전 표기는 PREPARE/SHIPPING 실제 버전만 사용, 내부 R/발행 ID는 검증·복구용 원문/DB/프로토콜에만 보존. 실제 배포 구성 변경 시 해당 manifest 버전 증가, 미변경 구성 유지, 동일 버전 다른 내용 재발행 금지. Dashboard 2026.12.15_3 commit 70541d4aa5122983435bb27958380f76bcb0e8b0: 인수인계 시작 문구 및 00_ACCESS_AND_VERSION.md, 정책 기준문서 필수화, 최신 요약 내부 번호 제거, 실제 다운로드명·최신 UI 및 보관 목록 표시 R 접미사 제거, 전체 발행 목록 페이지 조회. 기존 설치 ZIP과 서버 원본 경로/내부 번호 보존. 설치본 실제 버전 PREPARE 0.90.39 / SHIPPING 0.46.7 유지(웹/문서만 변경). JS 32개 구문 및 13개 검사 통과. 현재 채팅 GitHub/Supabase 읽기/쓰기 확인; 다른 새 채팅 연결 상태 및 실제 브라우저 ZIP 생성은 미검증. Vercel 상태 별도 조회.


## 2026-12-15 — Cross-platform handoff and per-message project record
- User requires a platform-independent handoff usable by authorized ChatGPT/Claude/Claude Code clients. Dashboard 2026.12.15_4 includes connection runbook, offline tooling and version rules; Vercel deployment succeeded. Record each project-related request/decision/confirmation/issue in the private server journal, including no-code turns. Keep public worklog limited to non-sensitive summaries.
- Current repository visibility is public: do not upload private installer or handoff archives, private journal contents or credentials. Use authorized private server publication. Existing GitHub release workflow is reference-only until a safe private release route is verified.
- Current manifest-driven installer verified by exact known script checksum; legacy strict version validation and ZIP hashes remain required. Dashboard, Python validator and Edge validator aligned. No new installer version or operating records changed; actual external-client sign-in, full publication and Windows tests remain unverified.


## 2026-12-16 — 대시보드 2026.12.16_1
- 업장메모 월 필터: 전역 modal input width:100%!important가 월 선택을 한 줄 전체로 밀어냄. 범위 한정 CSS로 142px 월 선택, 38×36px 좌우 버튼, 월 이동/빠른 선택 묶음과 좁은 화면 줄바꿈, 현재/전체 기간 선택 표시. 기존 한국시간 월 범위, 조회·보존·권한 유지.
- 배송자동화 영상: 5초 polling에서 기존 결과와 버튼 문구를 매번 초기화하던 코드 제거. ping/status 완료 후 한 번만 변경된 결과를 렌더링, single-flight 중복 방지, 수동 조회 버튼 상태 복원. 기존 5초 polling과 15분 추적 유지. 확장/DB 업무 자료 변경 없음.
- index.html commit 4f2ebbad05d2c4754c96082503cd5470a09df0d2; main 버전 재조회 일치. Node 모의 테스트 통과(조회 중 기존 결과 유지, 중복 호출 방지, 동일 결과 DOM 변경 없음, 추적 표시, 오류/수동 버튼 복구). Vercel 확인 상태: success. 실제 사용자 PC 화면 및 반복 현상 해결 여부 현장 미검증. PREPARE 0.90.39 / SHIPPING 0.46.7 유지.


## 2026-12-16 — PREPARE V0.90.40 / SHIPPING V0.46.7
- 사용자 잘크톤 망고 1+3통 분리 확인 후 동일 실물 합산, 예상잔여 줄바꿈 요청 및 기존 작업 취소 후 재집계 예정.
- 0.90.39 원본 ZIP 기반 prepare_list.js: 확인된 조아제약 젤리 잘크톤 30포 선택형/단독형 망고·블루베리 맛별 공통 물리 키, 기존 블루베리 옵션명 뒤 제목 맛 추가 표기 호환. 정상 동일 실물은 한 행으로 합산, 다른 규격/맛/혼합 불확실한 경우 새 규칙 적용 제외. 기존 포장/송장/품절 및 일반 상품 로직 유지. panel.js: 예상잔여 수치 아래 재고 미확인 한 줄, 중앙정렬, 열폭 11→13%, 상품명 30→28%. PREPARE manifest/panel.html, README, integrity 변경. 60개 중 6개 변경, 54개 원문 동일. SHIPPING 무변경.
- Node JS 구문 2개, 실제 함수 모의 테스트(4/1통, 재고계획, 품절 제외, 불명확/상이 맛·규격, 기존 재고키, 잔여 표시), ZIP CRC/내부 SHA/기존 발행 검증기 통과. 서버 신규 발행 ID35, 791705 bytes, SHA256 4d1454ba660dbf1efa43c076c23ceb97230f6c8acef8126afcb858a075b462d1; 원본 payload 및 후보 해시 검증 후 삽입, 별도 서버 재조회 size/hash 일치. Journal ID78. 기존 릴리스/운영자료 무변경. 실제 Windows 설치, Chrome 실행버전, 현장 재집계 및 인쇄 미검증. 작업 취소·작업창 닫기 후 최신 통합 설치, 이미 완료된 송장/재고의 중복 실행 금지.


## 2026-12-16 — PREPARE V0.90.41 / SHIPPING V0.46.7
- 사용자 승인: 기존 포장지시 양식 유지, 수령인 이름들을 큰 빨간 타원으로 묶고 칸 내부 이름 사이에 크게 합배송 표기. 별도 열/행/여백 추가 또는 글자 가림 금지.
- 원인: 기존 merged 조건은 고유 주문번호 2개 이상이므로 동일 주문번호의 다상품행은 합배송 표시 누락. 기존 printGroups/deliveryKey(수령인·우편번호·주소) 유지, 그룹 상품행 2개 이상에 combinedV41 적용. panel.js/panel.html 전용 CSS: 2.5px 빨간 테두리, 1px 좌우 여백, 16px 굵은 합배송 글씨 절대위치. 기존 역사 문서 combinedGroup 스타일 보존. 제외 필터 후 한 상품행만 남으면 CSS로 표기 제거. 송장/재고/주문 처리 변경 없음.
- Node 구문 및 실제 렌더 모의검증: 동일 번호 2행, 상이 마켓/번호 동일 배송지 3행, 다른 주소 및 누락 주소 비묶음, 8개 행 보존. Chromium HTML 모의검증: 그룹 2/3행, 이름 비겹침, 모든 셀 좌표·크기 기존과 동일, 단일행 표시 없음; 테스트 PDF 생성 성공. Windows 실제 확장/인쇄와 여러 페이지를 넘기는 초대형 묶음 미검증.
- 0.90.40 ZIP 기준 60개 중 5개 변경(panel.js, panel.html, PREPARE manifest, README, integrity), 55개 원문 동일, SHIPPING 무변경. CRC 및 내부 SHA 56건, 발행 검증기 통과. Supabase 신규 발행 ID36, 793930 bytes, SHA256 a4ef168e4d102f81064ecfd10f55b27d696646ce02e35c02492a2023a3c9af3f. 별도 서버 재조회 size/hash 일치. Journal ID79. 기존 릴리스 및 운영 데이터 변경 없음. 최신 통합 설치 후 실제 PC 미리보기 확인 필요.


## 2026-12-16 — PREPARE V0.90.42 / SHIPPING V0.46.8
- 확정 합배송 정책: 로젠 원본 엑셀·개별 송장 발행 수 유지. 현재 추적 대상의 동일 배송인/주소/공통 연락처 및 접수일 확인 후 가장 낮은 발행 송장번호를 공통 사용. 모든 송장 출력 확인 전 대기, 기존 등록번호 충돌 또는 일부 처리 이력 시 자동등록 보류. 주문수집 단계 생략하지 않으며 기존 완료건 재실행 금지.
- PREPARE tracking.js, SHIPPING background.js·linked_shipping.js·panel.js, 양쪽 manifest/panel.html, README, integrity 변경. 원본 0.90.41/0.46.7 대비 60개 중 10개 수정, 50개 내용 동일. 사용자 제공/이미 설치한 파일 그대로, CRC 및 내부 SHA 56개 일치. 서버 release ID37/revision29, 797255 bytes, SHA256 3b499f50a57eeab471880d422122935899327ddb81790fed00399daa9a9320ef. 최초 전송 해시 불일치로 등록 중단 후 재시도 성공, 독립 서버 재조회 크기/해시 일치. 운영 자료 변경 없음. 대시보드 최신 발행 동적 조회 유지, ZIP 인수인계 포함. 사용자 설치 보고됨, 실제 Windows/Chrome 실행 버전 및 Cafe24/로젠 실동작은 미검증. 배포·기록을 빼먹지 말고 매 작업 완료 전 확인할 것.


## 2026-12-16 — V0.90.43 / V0.46.9 테스트본
- 동일 주문번호 복수 상품행 배송 누락 및 완료 오판 수정 요청. 동일 배송지 최저 송장, 다른 배송지 분리, 로젠 출력 유지. 포장지시 수량 의심 경고만; 기존 설정과 재고 변경 금지.
- 테스트 ZIP 803615 bytes, SHA256 324cfff7235e7b56ad84b787143799a5b51f345393ba171a675bbd705ae43946, CRC 정상, 기존 대비 9개 파일 변경. 실카페24 검증 미완료. 기록 시점 서버 최신 ID37 0.90.42/0.46.8, 신규 서버 발행 미완료. 사용자 오늘 추가 주문 테스트 예정. 운영 데이터 변경하지 않음. 설치본과 서버 발행 및 인수인계 동시 관리 원칙 재확인.


## 2026-12-16 — V0.90.43 / V0.46.9 서버 발행 완료
- 직전 기록의 서버 발행 미완료 해소. Supabase release ID38/revision30, 803615 bytes, SHA256 324cfff7235e7b56ad84b787143799a5b51f345393ba171a675bbd705ae43946. 로컬 원본 CRC 정상 및 서버 독립 재조회 해시/크기 일치. 실제 Cafe24 현장 검증은 아직 필요. 운영 주문/재고/송장 변경 없음.
- **필수 작업 완료 기준(사용자 재확정):** 매 요청 수정본 제작 → 원본 검증 → 대시보드 최신 통합 설치파일 서버 발행 및 독립 재조회 → 인수인계 ZIP에 최신 설치파일·버전·변경/취소·오류/미검증 사항 반영 및 확인. 사용자의 별도 요구 없이 함께 완료해야 하며 하나라도 미완료이면 전체 완료로 표시 금지. 대시보드 동적 ZIP 생성 구조 유지. 이후 Codex 등 모든 작업자 동일 준수.


## 2026-12-16 — 약국관리 대시보드 2026.12.16_2
- 대표자 전용 스케줄 설정 추가, 기존 핑크색 제외 재직자 10명 전환. 일반 담당자 스케줄 필터 및 서버 제한 정책 적용. 기존 근무기록 및 급여값 유지.
- 권한 저장 실패 원인 homeshop 허용 목록 누락 수정. 신규 atomic RPC 연결. 유정상 계정 권한 0건 확인, 확인된 스케줄 보기/수정만 복구. 기타 기존 권한 정확한 목록 미확보. 빈 화면 안내 추가.
- 메모 발신자 제외 및 읽음/읽지 않음 표시, 서버 확인 처리 가드 추가. 기존 메모 확인 상태 유지.
- 활동이력 열폭 제한, IP/별칭 표시 및 미기록 표시. 당일 로그인 21/21, 로그아웃 4/4, 업장전환 16/16 IP 기록 확인. 노무사 셀 수정 5건 IP 누락, 원인 및 신규 기록 개선은 별도 확인 필요. 기존 누락 IP 임의 복원 금지.
- index commit 2cab4061d74f4c3f83e0622298a383e9887008d8 Vercel success, inline JS 구문 검사 통과. 실제 계정별 브라우저 및 권한 저장 롤백 검증 미완료. 커머스 설치본 0.90.43/0.46.9 변경 없음.


## 2026-12-16 — Claude 직접 연결 인수인계 원칙
- 사용자 재확정: 최초 공식 GitHub/Supabase 연결 후 자연어 요청만으로 직접 소스/DB 수정, 검증, 배포 및 기록. 사용자가 index.html을 매번 수동 전달하거나 SQL을 직접 실행할 필요 없도록 한다. 실제 2026.12.16_2 배포 사례 및 연결 제한 대응을 AGENTS.md에 추가. 서버 journal 기록을 동적 인수인계에 포함. 대시보드 코드 및 설치본 변경 없음. Claude에서 실제 쓰기 연결 및 다운로드 검증은 미실시.


## 2026-12-16 — 약국 대시보드 2026.12.16_3 / _4
- _3: 활동이력 6열 비율형 전체폭, 4개 요약 카드, 필터 재배치. 직원 기본조건과 날짜별 이력 저장 오류 감지 및 서버 재조회 검증, 명시적 시간 없는 숫자근무 휴게값 기본조건 사용. 사용자 지정 직원의 기본/이력 퇴근 19시 정정 및 서버 재조회 확인; 기존 근무·급여 기록 변경 없음. 병가 사유 입력 추가. 사용자도 기존 근무조건 최종 수정 저장 후 반영 확인. commit 1290ae3abb05eda03c208df6c205564f30661f4c Vercel success.
- _4: 일반 스케줄 상세를 셀 근처 370px 팝업으로 변경, 소정/실제/차이, 출퇴근·휴게, 반차 선택시 실근로, 전 코드 사유, 메모 있는 칸만 파란점·내용 hover. 숫자 변경 시 구 코드의 시간/메모 잔존 방지, 월간 숫자 입력 후 blur 시 차이 및 미입력 사유 팝업. 상세 저장 시 차이/결근/병가 사유 필수; 직접 입력의 기존 선저장 구조 때문에 닫기 시 사유 없는 숫자 변경은 남을 수 있음(강제 차단 미검증). 사유만 수정 시 기존 근무시간 불변, 경조사 기존 기간 편집 유지. INSERT audit 사유 포함. commit d4c038533ae3e89e618485a052fc5c3fb51287fa, inline JS 구문 검사 통과. 실제 브라우저/주간 직접입력 및 서버 저장 경로 검증 필요. 커머스 설치본 미변경.


## 2026-12-16 — 대시보드 2026.12.16_5 고정요일 편성 원칙
- 직접입력 근무조건 저장은 기존 스케줄 유지. 고정요일 auto는 적용일부터 해당 이력 적용 구간의 현재/선택월 말까지 빈칸 생성 및 AUTO_EMP_PATTERN 표시된 일반 근무·휴무 재계산. 월 조회 시 auto 직원 빈칸 생성. 마감월, 수기/휴가 기록 보호. 기본채우기 신규 행에도 자동표시 저장. 기존 현재월 상세규칙 강제 동기화 옵션 제거.
- 사용자 지정 대표자 전용 10명 동일 근무조건 정리 요청: 각 입사일 유지, 09~13:30, 휴게30분, 4h, 월~금, 주20h, auto. 조회 결과 기존 자동 3h 756건/휴무308건, 마감월 없음. 운영자료 일괄 수정 요청 도구 보안 검사 차단; 재조회 1명만 정정, 7개 조건 존재. 실제 일괄 정정 미완료. 우회 실행하지 않음.
- index commit 2deee25b855d55f66cb5705f2ca2017d1d0792c0; JS 구문검사 통과. 인증 브라우저 실제 저장/월 조회 검증 미실시. 커머스 설치본 변경 없음.


## 2026-12-16 — 대시보드 2026.12.16_6
- 직원관리 재직자 체크박스 연동 근무조건 일괄 적용, 대표자 전용 선택 버튼. 기준 직원 불러오기, 항목별 체크, 요일 미지정 직접입력, 직원별 입사일 또는 공통 적용일 선택. 적용 전 대상별 조건 확인, 저장 결과/제외/오류 표시. 입사일 및 이후 조건 이력 유지. 상세요일 규칙 충돌 대상 제외. 기존 자동편성 함수 호출, 수기/휴가/마감 보호. 자동편성 직원 상세팝업 및 특수코드 팝업에 확인 후 기본근무 복원. 동일값 단순 저장/포커스 이동으로 자동표시 소실 방지, quickSave 수기표시 보완.
- commit d31236a35a9f2321d2f1e3e30ffdb7fa0e176e64, JS 구문검사 통과. 실제 인증 UI 및 일괄 저장 검증 미실시. 직원 자료 일괄 정정은 대표자 화면에서 명시 적용해야 하며 이번 배포만으로 변경되지 않음. 직원별 순차 처리라 일부 실패 시 결과 확인 필요. 커머스 설치본 변경 없음.


## 2026-12-16 — 대시보드 2026.12.16_7 / 송장 추적 지연 조사
- 사용자 요청으로 직원관리 대표자 전용 선택 단축버튼 및 전용 핸들러/표시 코드만 제거. 개별 체크, 일괄 근무조건 적용, 대표자 전용 권한, 삭제 및 스케줄 보호 로직 유지. index commit 742b5609c1cb455bd48068445fc885a9852025d9, 36개 inline script 구문 통과 및 main 재조회. 운영 직원자료 변경 없음. 실제 인증 UI 검증 필요.
- 송장 출력완료 자동조회 지연 보고. 서버 집계상 자동연동 true, 5건 pending, 255건 누적 완료, 마지막 로젠 조회 16:42:38 KST, 서버 저장 16:42:47, 이전 연결 유효기간 16:45:48 종료. 정상 15분 주기 미기록. 0.90.43 tracking.js는 pending 및 공통 서버 세션 필요, lease 갱신/재개 실패 시 조회 전 중단, 로컬 알람/실패 상태는 서버 조회만으로 확정 불가. 연결/다음 조회/최근 시도 및 오류를 실제 대시보드 화면에서 확인 필요. 운영 주문/송장/재고·설치본 변경 없음. PREPARE 0.90.43 / SHIPPING 0.46.9 유지.


## 2026-12-16 — 수동 서버 연결 직후 자동추적 재개 확인
- 연결 버튼을 누른 직후 15분 예약이 복구되어 실제 조회 시작 확인. 원본 tracking.js: 공통 세션 lease 부재 시 주기 alarm 및 watchdog 제거, native wake 활성 여부는 alarm 존재에 종속. Chrome 재시작 시 session 인증/lease 소실; 기존 승인된 자동 인증 및 동기화는 PREPARE panel 초기화 경로에 존재. Windows wake는 기존 Chrome 프로세스 존재 시 종료. 자동추적 의사·Windows 예약과 연결 상태를 분리하고 승인된 자동 인증/최신 서버 동기화 및 실패 재시도를 연결해야 함. 명시적 정지, 다중 PC, 기존 작업/저널/중복방지 보호 필수. 소스 조사만 완료, 설치본 및 운영자료 변경 없음. PREPARE 0.90.43 / SHIPPING 0.46.9 유지.


## 2026-12-16 — PREPARE V0.90.44 / SHIPPING V0.46.10 로컬 테스트본 (서버 미발행)
- 사용자 재연결 후 추적 5건 중 2건 완료, 3건 확인 필요. 3건은 서버 송장 처리 저널 없음에도 기존 재전송금지 사유로 표시. 최초 대조 실패의 상세 원인은 이전 코드의 사유 덮어쓰기 때문에 미확정. 사용자 화면상 동일 배송지 2건과 다른 배송지 1건 구분, 아래 신규 2건은 이번 작업 대상 외.
- 0.90.43/0.46.9 원본 해시 검증. tracking.js/shared_writer.js/shared_external.js: 추적 의사와 Chrome alarm/Windows 예약을 연결 세션에서 분리, 실제 인증된 기존 동일 PC의 fenced lease metadata만 로컬 보존(인증 토큰 영구저장 금지), 기존 대시보드 origin/nonce/실제 helper tab 검증 유지, 정확한 기존 기준 해시/리비전 일치 및 resume_tracking_r13 RPC 성공 때만 복구. 다른 PC/서버 변경/미저장 차이는 차단하고 예약 유지. 최초 정상 연결 필요, 명시적 PC 전환 정지는 유지. paired SHIPPING >=0.46.10 필요.
- logen_audit.js, SHIPPING background.js/linked_shipping.js: 원문 주소 비교(명시적 우편번호/행정구역 표기 및 공백 정규화, 숫자 하이픈·동호수 보호), 모든 지정 상품행과 실제 저널 확인, journal-free blocked 재대조, 실제 attempted/done 유지, 입력/대조 실패 사유 보존. 주문 수집·재고·로젠 발행·이전 저널 미변경. 기존 그룹 합배송 최소 송장 및 전체 상품행 제출 검증 유지.
- 60개 ZIP entry 중 12개 변경/48개 uncompressed 내용 동일. 전체 JS 구문, 12개 모의 시나리오 그룹 및 Chromium fixture 4개 상품행/3주문/rowspan/수령인 별도행 통과, CRC·기존 발행 검증기·내부 manifest SHA 일치. 후보 ZIP 810130 bytes, SHA256 80ed4b7b3fcdcfafa6b70009bf3c1f59d565eef4ea1e4b6acd58eab482a3669e. 다운로드 파일 88_COMMERCE_UNIFIED_PREPARE09044_SHIPPING04610.zip. 실제 Windows 재시작/Chrome 알람/카페24·로젠 자동등록 미검증. 로컬 바이너리를 현재 Supabase 연결로 직접 전송할 수 없어 서버 최신 0.90.43/0.46.9 유지, 신규 후보 미발행 및 동적 ZIP에 파일 미포함. 운영 데이터 미변경. 완전 배포 완료로 표시 금지.


## 2026-12-16 — V0.90.44 / V0.46.10 server publication completed
- User canceled the three previous problem orders; do not retry them. Next new order will be used for actual verification. The user reconfirmed dashboard download and full-project handoff as mandatory completion priorities.
- Verified original ZIP and candidate with existing verifier, CRC/manifests/checksums. Exact private-server reconstruction from the verified previous bytes and compact delta (468 instructions, locally reconstructed byte-for-byte); transactional baseline/version/duplicate/hash/size guards. Published PREPARE 0.90.44 / SHIPPING 0.46.10, 810130 bytes, SHA256 80ed4b7b3fcdcfafa6b70009bf3c1f59d565eef4ea1e4b6acd58eab482a3669e. Independent server query decoded stored payload and matched size/hash. Latest published package supersedes previous pending local-only note. Existing package and operational records unchanged. Dashboard dynamic ZIP uses the verified latest two packages and all master/journal records; actual authenticated browser download and real Windows/Cafe24/Logen execution not yet verified. No dashboard code changes required for latest registry selection.
- Offline compact delta generator improves future connected publication without transferring the entire binary through chat or public GitHub. Keep current baseline verification and private server transaction. Do not rerun publication SQL after successful insert.


## 2026-12-16 — 대시보드 2026.12.16_8 88커머스 숨김 메뉴 진입 수정
- 사용자 서버 표시 설정 automation,homeshop 두 개 정상 저장 확인. 기존 기본 진입/월·업장 전환에서 자동화 키를 일반 시트로 넘기고 기존 매출/비용 시트 fallback하며 숨김 설정 확인 전 열리는 오류. 설정 로드 완료 후 표시 허용 메뉴만 라우팅, automation 전용 openCommerceAutoCenter, 홈쇼핑/자료조회 별도 분기, 숨긴 시트 직접 진입 방지, 월 변경 시 현재 허용 일반 시트만 갱신, 설정 실패/허용 메뉴 없음 안내. 기존 매출입력 우선순위는 표시 허용 시 유지. 메뉴 설정 DB 및 업무 자료 무변경. index commit ae659366afb854c7be7d2de5f6d374373ed6d8b8, inline JS 36개 구문 및 메뉴 라우팅 10개 모의검사 통과, Vercel success, main 버전 2026.12.16_8 재조회. 최신 설치본 PREPARE 0.90.44/SHIPPING 0.46.10 실제 서버 해시/크기 일치 유지. 동적 handoff 최신 소스/설치본/작업기록 수집 유지. 실제 로그인 브라우저 첫 진입·메뉴 설정 및 다운로드 미검증.


## 2026-12-16 — 대시보드 2026.12.16_9 접속/수정이력 분류 및 전체 조회
- 사용자 접속/수정이력 업장 및 관리자 구분 불편 보고. 서버 조회 당시 오늘 수정 2707건(기존 API 화면 1000건), 최근7일 수정2873/접속238. 대시보드 2026.12.16_9: 업장/사용자 별도 열, 업장 색상 및 업장→사용자 그룹 헤더/클릭 필터, 최신 시간순 선택, 직원명/일자/변경내용 검색, 오늘/최근7·30일/상단 선택 월 기간, 필터 선택 유지, 기간별 500건 분할 조회(10만건 안전 한도 초과 시 명시 오류), 60건 화면 페이지. 원래 개별 복구/접속 세션/IP 이름 기능 보존, 하단 원본 접속 상세는 최근300건으로 명시, 세션 조회 기존 1000한도 유지. 기존 업무자료·권한·DB 기록 변경 없음. index commit fb5b0f065b8460ad4d55ad0a5cfc1662288fd743, 36개 JS 구문/날짜 경계 3개/모의 UI 7개 및 2707건 6회 분할 로드 성공. Vercel success 및 main 버전 재확인. 최신 설치본 PREPARE 0.90.44/SHIPPING 0.46.10 유지, 서버 저장 해시/크기 재검증 일치. 전체 handoff 동적 수집 구조 유지. 실제 인증 브라우저/다운로드 확인 미실시.


## 2026-12-16 — 대시보드 2026.12.16_10 공통 관리자 메뉴 및 활동이력 간소화
- 사용자 요청: 최고관리자 사용자/권한·접속/수정이력 메뉴를 약국/88커머스 공통 표시, 활동이력 상단에 업장·관리자 조합 버튼 나열 제거, 업장 및 사용자 선택 시 해당 기록만 확인. 기존 CSS가 커머스 외 메뉴 전체를 숨긴 것이 원인. 공통 관리자 메뉴 2개 및 구분선만 제외하고 기존 canViewModule 관리자 권한 유지, 활성 관리자 화면 유지 및 활성 메뉴 표시 조정. 활동이력 그룹 버튼/그룹 제목/정렬 선택 제거, 기본 최신 시간순, 업장·사용자 드롭다운 단일 선택 조합 및 초기화, 기간/활동/검색/60건 페이지 및 기존 전체 기간 조회 유지. 하단 접속 상세와 세션에도 업장·사용자 필터 적용. index commit a580ffdae0a8a5cc6b4628ed9c9a60a96919569e, JS 36개 구문, 필터 모의검사4개 및 권한3개 통과, main 2026.12.16_10 및 Vercel success 재조회. PREPARE 0.90.44/SHIPPING 0.46.10 유지, 서버 실제 파일 크기/해시 일치. 동적 인수인계 자료 갱신, 기존 업무 데이터 및 권한 변경 없음. PC 웹 실제 인증 화면/다운로드 미검증.


## 2026-12-16 — PREPARE 0.90.45 / SHIPPING 0.46.10 로젠 로그인 검증 개선 및 서버 발행
- 사용자 자동추적 중 로젠 로그인 경고 발생, 확인 후 기존 아이디/비밀번호 표시 보고. 이번 두 이미지 파일은 도구에서 조회되지 않아 경고 문구 및 원인 확정 불가. 기존 V0.90.44 코드: 추적에서 폼 이벤트 동기화 전/후 활성화 순서 불완전, 최종 검사가 임의 입력란만 확인하고 이전 좌표 사용. V0.90.45 수정: 실제 로젠 origin/활성 탭/전경 창/문서 포커스 및 정확한 단일 ID/PW/로그인 버튼 확인, 자동완성 5회 안정 확인, 동일 값 input/change 이벤트 재반영 후 대기, debugger 연결 후 fresh hit test와 실제 클릭 최대 1회, 불확실한 클릭 재시도 금지, 페이지 검사/마우스 이벤트 타임아웃. 기존 수동 실행 로그인 경로도 동일 검사 사용, 인증 토큰 보호 및 기존 자동조회 예약/공통서버/중복방지/주문·재고 로직 유지. 60개 ZIP 중 6개 변경, SHIPPING 파일 전부 동일. JS 구문 전체, CRC/56개 manifest checksum, Chromium 로컬 모의 폼(실제 사이트 아님, fixture에서만 origin 검사 분리) 빈칸/지연/입력 이벤트/이동 버튼/overlay/잘못된 입력란 검증 통과. 서버 private exact delta 331 instructions transaction 발행 및 독립 payload size/hash 재검증 완료. PREPARE 0.90.45 SHIPPING 0.46.10 R32, 808023 bytes, SHA256 3921e0f3822833d3ae002516d7358b7534e2b962efbd156e20692bcc63b534ac. 대시보드 2026.12.16_10 유지. 사용자 취소한 3건 재처리 금지, 내일 신규 주문에서 실제 Windows/Chrome/로젠/카페24 및 관리자 화면 확인 예정. 운영 데이터 변경 없음. 실제 브라우저 다운로드/로그인/송장등록 미검증.


## 2026-12-17 — 재고·미출고 개선 10단계 중 1단계
- 사용자 승인: 단계별 발행, 기존 인쇄 서식 유지(필요한 줄·칸만 추가), 기존 운영자료 유지. 기준 PREPARE 0.90.45 / SHIPPING 0.46.10.
- 실제 설치본 `88_PREPARE/extension/inventory.js`에 읽기 전용 `invOrderFoundationV46`, `prepStockAuditStage1` 구현. 기존 prepSummary/invKey/invGroupOrders 재사용, 주문별 정확한 필요량, 기존 적용 이력 및 배송보류 분류, 충돌 시 차감 후보 차단. 아직 실행 경로 미연결(2단계에서 송장 성공 차감 연결). 기존 소스 동작 및 출력 서식 유지.
- PREPARE 0.90.46 / SHIPPING 0.46.10 전체 ZIP 발행, 809072 bytes, SHA256 a3173c4c703bf36212dd9bb3648fedda51f859ef91fb6025689c833d74e975c9. 서버 실제 저장 바이트 및 최신 등록 독립 재조회 일치. 변경 5개(재고 JS, PREPARE manifest 및 panel 버전 표기, README, integrity), 나머지 55개 동일. 서버 journal 107.
- Node 모의검증 15개, JS 문법 검사, ZIP 60개 CRC 및 체크섬 검사 통과. Windows CMD/Chrome 실제 설치 및 현장 작동 미검증. 운영 주문, 재고, 인쇄 서식, SHIPPING, 대시보드 변경 없음. 다음 2단계는 카페24 성공 증거와 차감 이력·서버 원자성 연결. 기존 준비완료 차감과 이중 반영 방지. 과거 취소 주문 재처리 금지.


## 2026-12-17 — 재고·미출고 개선 10단계 중 2단계
- 기준 PREPARE 0.90.46 / SHIPPING 0.46.10. 신규 작업만 invoice_stock_v47.js에 등록하여 기존 SHIPPING journal done 주문만 주문별 차감. attempted/실패/이전 주문 제외. 기존 전량 챙김 자동 차감과 중복 제거. 한 로컬 쓰기 및 기존 revision 서버 저장, 주문별 차감 이력 보호, 부족/불명확 재고는 보류(4단계), 실제 챙김 확인 후 수량 반영. 재고 전용 복원 시 신규 이력 보호.
- PREPARE 0.90.47 / SHIPPING 0.46.10 R34, release 42, journal 108. ZIP 821844 bytes SHA256 086d6eae5af713ecd45bb8b78240685c7fe0eb22324b7d5b7143f86ea3f1e933. 서버 저장 해시/크기 독립 재조회 일치. 61 파일, 57 checksums, 기존 53 파일 동일. 신규 모의 30/30, 1단계 재검증 15/15, JS 문법/CRC 검사 통과. 기존 인쇄 서식·SHIPPING·대시보드 및 운영자료 변경 없음.
- 실제 Windows CMD/Chrome/Cafe24 및 일괄 성공 판정 현장 미검증. 3단계 직접 수정 우선순위와 PC 동시성 보강 전 중간 설치본 혼용 금지. 4단계 마이너스 정산, 이후 이월·출력 등 순차 구현. 기존 취소 주문 재처리 금지.


## 2026-12-17 — 재고·미출고 개선 10단계 중 3단계
- 기준 PREPARE 0.90.47 / SHIPPING 0.46.10 서버 release 42 및 실제 ZIP SHA256 일치. 3단계 사용자 승인 범위만 수정.
- panel.js: physicalLockV48/physicalGateV48/physicalCommitV48, 재고관리와 첫 팝업 직접 입력의 동일 88-physical-stock 잠금·서버 연결 확인·revision 저장 응답 검증·직접수정 audit. product_manager.js 서버 저장 확인 표시. tracking.js 서버 lease 확인 후 스냅샷 재조회. shared_writer.js 기준 marker revision 및 응답 token 검증. shared_bridge.js 서버 취득·적용 잠금, baseline 설정 순서, 보호 이력 비교. 기존 invoiceReconcileV47 재사용. 실재고 직접 수정 후 기존 완료 주문 재차감 금지. 저장 미확인 시 재연결 후 최신값 확인, 같은 증감 재입력 금지. 혼합 PREPARE 운영 금지.
- DB migration 20261216185816 commerce_inventory_guard_stage03_v48 적용: public.commerce_inventory_guard_v48 및 invoker trigger, 기존 V47 차감 이력/신규 작업 및 credited/직접수정 audit 보호, 중복 주문·기존 일괄차감 경로·신규 송장 증거/수량 검증. anon/authenticated 직접 실행권 없음. SQL fixture 9개 통과, trigger 활성 확인. 운영 snapshot rev490 유지. 업무 저장 함수 기존 권한 및 PC 전환 방식 유지.
- Node 모의테스트 13개 + 기존 45개 회귀 테스트 통과. ZIP 61개 CRC/57개 체크섬, 변경 9개/52개 동일, SHIPPING 및 인쇄 서식 유지. PREPARE 0.90.48 SHIPPING 0.46.10 R35 release id43, 825262 bytes SHA256 cbc1fdc2a1f898bf5abf5d04e7eb6a605f646ac28f9fc2aff1869fb3623a9d4e. 서버 실제 바이트/해시 재조회 일치. 대시보드 2026.12.16_10 유지. Windows/Chrome 실제 PC 동시 접속, 실제 송장/인쇄 미검증. 재고 부족 음수 처리 4단계 예정. 운영 주문, 재고, 직원/급여 데이터 변경 없음.


## 2026-12-17 — 재고·미출고 개선 10단계 중 4단계
- 기준 0.90.48/0.46.10 release43 ZIP. inventory.js invDebtV49/invNextBringV49/invDebtDisplayV49: 주문별 부족수량 이벤트, 실제 가져온 수량의 부족 정산 이벤트, 물리 재고 0 이상, 정산 잔여 음수, 정확한 분수 계산. invoice_stock_v47.js 기존 성공 저널 연동 유지, 부족 주문도 성공 차감 이력 기록, 이미 차감 주문 재차감 금지, 실제 챙김 수량 별도 확인 시에만 1회 반영(부분 챙김도 총수량 별도 확인). panel.js/product_manager.js/management_inventory.js 기존 재고 화면에 부족 안내 줄 추가, 미정산 상품 단위 충돌 방지. shared_bridge.js 부족정산 이력 보호. 기존 인쇄 서식/SHIPPING/대시보드 및 운영자료 유지. 신규 JS 14개+기존 58개 모의테스트 통과(4단계 의도된 부족 분기 기대값 업데이트), SQL fixture 7개 통과. 서버 migration 20261216190643 commerce_inventory_shortage_stage04_v49 적용, 기존 V48 및 신규 V49 trigger 활성, 익명/인증 역할 직접 실행권 없음. ZIP 61개 CRC/57개 checksums, 10개 변경 51개 동일. release44 R36 PREPARE0.90.49 SHIPPING0.46.10 827904 bytes SHA256 fe80ebb76e78203ccbd4af234187ce5dce7b56cd45ad2a2aae861f74e3e174fa, 서버 실제 저장 바이트 일치. 운영 snapshot revision490 전후 동일, 실제 Windows/Cafe24/로젠 및 브라우저 화면 미검증. 실제 미출고 체크/이월(5~6단계) 및 다음날 차용·결제리스트 합산(8단계) 미구현. 현 단계 부족은 재고 정산 의무이지 실제 출고 상태가 아니며, 다음날 추가 준비량 계산 헬퍼는 구현됐지만 포장/차용 리스트 자동합산은 아직 미연결. 혼합 버전 운영 금지.


## 2026-12-17 — 재고·미출고 개선 10단계 중 5단계
- 기준 PREPARE 0.90.49 / SHIPPING 0.46.10 R36 release44 및 ZIP SHA 일치. 기존 실제 출력 양식 유지 요청 반영. panel.js invPackAllocateV50: 원래 invOrderFoundationV46 및 invDebtV49 재사용, 주문번호 오름차순, 기존 deliveryKey/printGroups 및 동일 주문 연결의 전체 그룹 원자 배정, 기존 부족의무 우선, 실재고와 직접 입력한 챙김 수량만 배정, 자동 추천 제외. 미확인/부족 자동 체크. 수동 체크·해제는 같은 그룹/정확한 주문 상품수량 signature에 한해 유지, 변경 시 재검토. 부족 주문 수동 해제는 명시 확인. 기존 배송보류 및 송장/재고 전송·물품 챙김 이력 변경 안 함.
- 기존 renderPreviewR20Original, approvePhysicalPrint, printPacking 사용. 기존 6개 열 및 너비·포장수량·합배송 타원·차용리스트 CSS 유지, 포장지시 칸 내부 미출고 한 줄 추가. 실제 iframe에서 클릭/키보드 입력 후 동일 그룹 표시 동기화, 승인 source HTML에도 변경된 상태 반영, fingerprint 재검증. prepLatestReview.packReviewV50에 승인 그룹·signature·수동선택 저장, 기존 공통 저장 응답 확인 후 출력; 장기 이월용 독립 저널/실제 출고 완료 처리는 6단계에서 연결. 기존 보관 PDF 재인쇄는 읽기 전용. 신규 준비량 필요한 품목은 기존 재고 팝업에서 수량 확인 기회 제공.
- Node 신규 15개 및 1~4단계 회귀 72개 통과, Chromium 모의 DOM 7개 통과(합성 주문/Chrome 연결 mock, about:blank fixture UUID 대체; localhost 접근은 환경 정책으로 차단, 실제 확장 설치 미검증). 추가 줄 제거 시 원본 포장지시서 HTML 완전 동일, 미리보기 클릭/합배송 동기화/승인 HTML 일치 검증. ZIP 61개 CRC/57개 checksum; 5개 변경(panel.js, panel.html, PREPARE manifest, README, integrity), 56개 동일. release45 R37 PREPARE0.90.50 SHIPPING0.46.10, 836747 bytes SHA256 54966e928a4e3edfd72c822f8a8250569a56f5b6812b49e11eaa7bf815a17d46. 서버 실제 저장 바이트/해시 일치. 운영 snapshot revision490 전후 동일. 대시보드/SHIPPING/운영자료/DB schema 변경 없음. 실제 Windows/Chrome, 서버 저장 경로 end-to-end, Native 인쇄 및 Cafe24/Logen 현장 검증 필요. 중간판 운영 사용·혼합 금지; 체크만으로 송장/출고 완료/재고 상태 변경하지 않음. 다음 단계 6: 승인 미출고를 내구성 있는 주문별 서버 저널로 승격, 실제 출고 완료 및 일요일 포함 작업일 이월, 기존 송장 재사용·중복 방지; 기존 취소 주문 3건 소급 재처리 금지.


## 2026-12-17 — 5단계 보완: 완전 출고 주문 최대화
- 사용자 추가 요구: A 주문 2,2,3,2개 / 확보 6개 → 1·2·4번 전량 출고, 3번 전체 미출고 체크. 자동 부분 발송 금지. 이전 FIFO 단독 배정 대신 주문 단위 최대 완전 출고 건수 우선, 동률이면 주문번호 순서 우선. 합배송 및 복수 상품 주문은 원자적 그룹 유지, 수동 체크/해제는 자동보다 우선(수동 해제 수량 먼저 예약, 부족 시 기존 명시 경고), 기존 부족 의무 먼저 반영.
- panel.js invPackAllocateV50: 독립 상품 연결 그룹별 조합 탐색, 단일 상품 단일 주문 그룹 정확 최대 건수, 일반 다품목/합배송 sparse DP. 검색 한도 12,000 상태/60,000 전이 및 단일품목 500건 초과 동률 제한 시 가능한 조합 유지·인쇄 전 별도 안내. 기존 HTML 및 인쇄 디자인 그대로, 배송·재고·송장 실제 처리 미연결(6~9단계). 부족/미확인 주문 자동 분할 없음.
- 신규 9개(혼합 150개 전수조합 대조 포함), 기존 Node 87개, Chromium fixture 7개 통과. ZIP 61개 CRC, 57 체크섬, 기존 56개 동일. PREPARE 0.90.51 / SHIPPING 0.46.10 R38 release46, 840981 bytes SHA256 a04827aa5afea368b0b1db23c89c642df68e21174929b112fd3fbd256a195f9d. 최초 발행 델타 해시 불일치로 원자적 거부, 대체 정확 바이트 델타 발행 성공. 대시보드 2026.12.16_10 및 기존 운영자료 유지. 실제 Windows/Cafe24/로젠/프린터 검증 전, 중간 버전 운영·혼용 금지. 다음 6단계는 신규 V0.90.51 기준, 체크된 주문 전체만 영구 이월 및 기존 송장 재사용, 이전 취소 주문 3건 제외.


## 2026-12-17 — 재고·미출고 개선 10단계 중 6단계: 미출고 주문 자동 이월
- 기준 PREPARE 0.90.51 / SHIPPING 0.46.10 R38 release46, 원본 ZIP SHA256 일치. 5단계 최대 완전출고 배정 및 사용자 수동 체크 결과 그대로 사용. 기존 인쇄 HTML/차용결제/SHIPPING 유지. 신규 `prepCarryoverV52` 공통 서버 이력: 승인된 전체 주문/합배송 묶음, 주문별 서명·원본 13열·확정 포장지시·실물 환산수량, 최초 작업일 및 다음 작업일, 완료 상태를 보존. 기존 공유 `prepShippingJournalV1` 송장번호를 주문번호로 연결, 자동 새 송장 생성 없음. 이월 완료 이력도 보존, 다음 작업일 목록은 pending만 표시. KST 기준 일요일 제외, 토요일→월요일. 새 주문 0건일 때도 자동화 화면에 목록 표시. 송장 done 및 기존 재고차감 이력과 실제 전량 출고 사용자 확인 후 완료, 재차감 없음. 신규 준비 및 로젠 pending XLSX에서 이전 이월 주문 제외, background `currentXlsx` 수동/자동 전송 보호, 최초 자동 실행의 원 작업만 신규 송장 등록 허용. 최초 승인 후 송장 근거가 확보되기 전 중단된 이월 건은 자동 재등록 금지·확인 필요. 기존 5단계 승인 이전 이력 소급 생성 및 취소 주문 3건 재처리 금지. 7단계 원 포장지시서 통합, 8단계 차용·결제 집계, 9단계 전체 실제 흐름 연동 필요.
- DB migration 20261216194137 commerce_carryover_stage06_v52: 기존 snapshot allowlist에 prepCarryoverV52 추가, `commerce_carry_guard_v52` / invoker trigger 활성, 기존 이력 삭제·변조, 승인 없는 신규, 주문 행 일부 누락, 송장 및 차감 증거 없는 완료, 완료 재개 차단. 익명/인증 역할 직접 호출 금지. SQL fixture 8개(validator/추가/동일/완료/삭제/승인/송장/재개/행 검증 중 validator 포함 9개 동작) 통과; 운영 snapshot rev490/history5/carry0/valid=true, 기존 운영자료 무변경. Node 신규 21개, 기존 96개 회귀 테스트 통과. ZIP61 CRC/57 체크섬, 8개 변경/53개 동일. 실제 Windows/Chrome/Cafe24/Logen·프린터 및 실제 다중 PC 테스트 미실시, 중간판 운영 사용/혼합 금지. PREPARE0.90.52 SHIPPING0.46.10 R39 release47, 852839 bytes SHA256 8c135eba0c6f715ff6dbc8e9d97e1fcc846b886a1b948e03647d916db577c6d7. 서버 실제 저장 바이트/해시 재조회 일치. 웹 대시보드 2026.12.16_10 그대로.


## 2026-12-17 — 재고·미출고 개선 10단계 중 7단계
- 기준 PREPARE0.90.52 / SHIPPING0.46.10 R39 release47 실제 저장 SHA256 일치. 기존 6열 포장지시서와 CSS, 합배송 빨간 타원, 수량 표시 유지. panel.js carryPackingV53/carryRowsV53/carryValidatePrintV53: 다음 작업일 도래 이월 주문만 상단에 추가, 최초 미출고일/기존 송장 빨간색/미확인 경고, 전일·신규·전체 건수·수량. 기존 주문자료와 저장 포장문구 사용, 신규 중복 차단, 승인 후 이월 목록 재검증. 이월 출고 확인 표시 종이용이며 실제 완료는 기존 명시 확인 경로. history_print.js: 현행 인쇄 범위에만 이월 결합, 기존 보관 인쇄 보호, 승인본 보존 및 신규만 재인쇄 구분. 신규 0건에도 기존 미리보기 승인 후 이월 전용 Native packCarryV53 인쇄, XLSX/신규 송장등록 없이 기존 PDF·프린터 경로 사용. Windows host.ps1 실제 구동 미검증. 물품 추가 확보/차용결제 및 전체 물리 출고 배정 연동은 8~9단계.
- 기존 Node 회귀 117개 및 Chromium fixture 14개 통과(실제 확장/Native는 모의), 총131개. ZIP61 CRC/57 checksums, 7개 변경/54개 동일. PREPARE0.90.53 SHIPPING0.46.10 R40 release48, 860564 bytes SHA256 ca8a8afb7d8f03438b49254f33dc9279f26b1a9d2482aee60d897464d25769b9, 서버 발행 및 실제 저장 바이트 검증. 대시보드2026.12.16_10, DB schema/SHIPPING/운영자료 변경 없음. snapshot revision490, history5, carry0. 취소 주문3건 재처리 금지. 중간판 운영 및 혼용 금지, 실제 Windows/Chrome/Native/Cafe24/Logen 검증 필요.


## 2026-12-17 — 재고·미출고 개선 10단계 중 8단계
- 기준 PREPARE0.90.53 / SHIPPING0.46.10 R40 release48. carryNeedV54/carryMergeSummaryV54/carryAllocateV54: 최초 작업일 및 주문번호 순으로 이월 우선 예약, 불충분한 이월의 확보분도 신규에 배정 금지, 주문/합배송 전체 출고 원칙 유지. 남는 수량만 신규 완전출고 최대화. 이미 정산한 부족분과 신규 수요 중복 제외, 기존 BOX/최소단위 확인 및 유리수 계산. 차용·결제리스트 기존 열/CSS 유지 및 수량 안내 추가. 이월만 있는 날도 기존 준비+포장 양식 인쇄, 송장/XLSX 신규 생성 없음. 실제 챙김 확인 또는 아직 미준비 계획 취소, 기존 재고 예약은 입고/결제로 집계하지 않음. 기존 V47/V49 기록 재사용, 반복 확인·중복 정산 차단. 결제 실행 기능 아님. 기존 준비 후 실제 수량이 다르면 미준비 계획 취소 후 재확인. 실제 출고 완료는 전량 확보 및 기존 송장 증거 필요.
- 변경 7개 (panel.js, panel.html, manifest, prepare_list.js, native/host.ps1, README, integrity), 54개 동일, ZIP61 CRC/57 checksums. Node 신규21+회귀117, Chromium fixture8 통과. 서버 기존 V48/V49 guard 5개 합성 전이(10호출) 통과, 운영자료 직접 변경 없음. PREPARE0.90.54 SHIPPING0.46.10 R41 release49, 879109 bytes SHA256 0ab4d612855e4bb76c39ef6262482587257d271749ac2b62582b0b640a2881ab; 첫 발행 자료 JS 구문 오류 후 정상 발행/서버 실제 바이트 해시 재조회 일치. 운영 snapshot rev490/history5/carry0, DB schema/SHIPPING/대시보드2026.12.16_10 유지. 실제 Windows/Native/Cafe24/Logen 및 다중PC 통합 검증은 9~10단계 필요. 중간 버전 운영 및 혼용 금지. 취소 주문 3건 재처리 금지.


## 2026-12-17 — 9단계 전체·추가 자동화 통합 검증
- 기준 PREPARE0.90.54 SHIPPING0.46.10 R41 release49, 실제 서버/로컬 ZIP SHA 일치. 기존 운영자료 및 인쇄 서식 유지.
- panel.js: 기존 runAll 전체/추가 경로에서 일요일 출하 자동화 보류, 공통 서버 및 재고관리 활성화 확인. 이월 우선 배정 관련 carryScopeV55로 같은 날 신규 미출고 의무도 함께 조회. carryBeforeInvoiceV55: 새 송장재고 등록 전에 기존 실제 확보 재고를 오래된 이월 부족분에 정산, 신규 작업 opening/sources 갱신(기존 V49 부족 정산 이력 재사용, 입고/결제 아님). 주문 전체 행/내용 및 기존 이월·보류 제외를 로젠 업로드 직전 재검증. 추적 등록 실패 또는 서버 저장 미확인은 명확한 중단/재대조 복구 상태, 자동 재전송 금지. 실제 준비완료 체크 시 미출고/합배송 일부 선택 금지. 전체 백업에 이월 및 송장 저널 추가.
- invoice_stock_v47.js/panel.html: 실제 전량 준비된 주문이 없어도 저장된 이번 실제 챙김 계획과 동일 수량이면 별도 명시 확인 가능(invoiceReceiptOnlyV55, __receiptOnlyV55 timestamp in existing credited map); 실제 출고/챙김 주문 상태와 구분. 기존 차감/저널 규칙 사용. 실제 가져온 확인일 표시(정산 시각 별도). 계획 수량과 다른 실제 챙김은 임의 확정하지 않음.
- 기존 미출고 송장 미확인/전송 결과 불확실은 확인 후 복구 필요(자동 신규 송장 재등록하지 않음). 서버 schema/SHIPPING/대시보드 및 실제 인쇄 HTML 템플릿 변경 없음. 기존 취소 주문 3건 재처리 금지.
- Node 신규 17개(실제 runAll/registerTracking 함수 및 외부 어댑터 모의시험 9개 포함), 기존 회귀 138개, Chromium fixture 8개 통과. JS 문법, ZIP61 CRC 및 57 체크섬, 변경6개(manifest, panel.html, panel.js, invoice_stock_v47.js, README, integrity) 나머지55개 동일. 실제 Windows/Chrome 확장·Native 프린터·카페24·로젠·다중PC end-to-end 미검증. 중간판 운영·혼용 금지. 
- PREPARE0.90.55 SHIPPING0.46.10 R42 release50, 885398 bytes SHA256 8d10fe571a67bb2a8da16ce51b60f209c2f9d753cc609c0dcf18e13bf8818834. 서버 실제 저장 파일 재조회 일치. 운영 snapshot revision490/history5/carry0 유지. 10단계: 요구사항 전수 대조, 예외 복구 및 일관성 검사, 기존 인쇄 서식 유지 확인, 최종 통합판 발행; 현장 검증은 별도 표시.


## 2026-12-17 — 10단계 최종 전수검사 및 통합 설치본 발행
- 실제 기준 release50 PREPARE0.90.55 SHIPPING0.46.10, local/server SHA256 일치. 최초 8개 요구와 단계별 추가 요구(완전 출고 최대화, 동일 건수 FIFO, 오래된 이월 우선, 일요일 제외, 기존 서식 줄/칸만 추가) 전수 대조. 기존 운영자료 및 취소 주문 3건 변경 없음.
- panel.js 최종 수정: printPacking 보관 자료는 신규 주문만 있는 경우에도 승인된 실제 HTML 사용. receiptOutstandingV56/receiptCandidatesV56 및 stage9ConfirmReceiptV55: 실제 챙김 확인과 재고 정산 완료 분리, 미정산 과거 회차 선택, 이미 확인한 회차는 재입고하지 않고 정산 재확인, 취소 시 저장/재확인 없이 종료. 과거 회차는 불변 등록 수량만 명시 확인; 실제 이전 입고일·수량이 다른 경우 임의 소급 확정 금지. 정산되지 않은 상품은 확인 필요 표시. 기존 인쇄 템플릿/SHIPPING/대시보드/DB 스키마 변경 없음.
- Node 총163개(1~9단계155개 + 신규8개), Chromium fixture8개 통과, 총171개; 실제 외부 사이트/프린터는 mock. ZIP61 CRC 및 57 checksums, 5개 변경(panel.js, panel.html, manifest, README, integrity), 56개 동일. PREPARE0.90.56 SHIPPING0.46.10 R43 release51, 887292 bytes SHA256 ab0fd267ed94952ba2eed7b1305c5fec7573c8943361820fe2145060c8add127. 실제 서버 payload 크기/해시 독립 재조회 일치. 기존 release50 보존. snapshot revision490/history5/carry0 유지. V48/V49/V52 trigger 활성 재확인.
- 10단계 개발/모의검증/서버 발행 완료. 현장 Windows CMD 설치/Chrome 확장·Cafe24·Logen·Native 인쇄/복수 PC 실제 작동은 미검증; 모든 작업 PC 동일 버전 설치 후 첫 실제 신규 주문 소량으로 확인. 기존 송장 미확인/실제 물품확보 수량·날짜 불일치/과거 작업은 자동 추정 금지 및 확인 대상으로 유지. 복잡한 주문 조합 탐색 한도 안내 유지. 인쇄/송장입력은 실제 발송 완료 아님. 구버전 혼용 금지, 운영 주문/재고/직원 및 급여 데이터 변경 없음. 롤백은 신규 이력과 서버 보호 규칙을 보존해야 하며 단순 구버전 재설치 금지. 실제 현장 결과 기록 후 검증 상태 갱신.


## 2026-12-17 — 11단계 운영 안정화 개발 후보 (정식 발행 보류)
- 사용자 확정: 토요일·일요일·국가공휴일(대체/임시 포함) 출하 금지. 11-1 최초 로젠등록 복구, 11-2 이월 주문취소 및 정산, 11-3 실제 챙김 수정, 11-4 자동추적 사전 확인, 11-5 공통 출하 달력, 11-6 대시보드 시작/종료 및 주기 공통설정.
- 기준 PREPARE0.90.56 SHIPPING0.46.10 release51 R43. 실제 로컬 소스 7개 변경/2개 신규, 기존 GitHub index.html SHA28ee805b13af6d6fbaa145c1384213f9031c8a7a 대시보드 후보 작성. 주문별 전송시도 서버 저장 확인과 최초 등록 복구 근거, 로젠 삭제 대조, 추적 활성화/peer 확인, 이월 취소 수동 확인 및 미확인 시 차단, 승인 전 챙김 수량 재확인, KST 공통 시간·토일·공휴일 판단 및 Chrome/Windows wake 후보, 설정 권한과 revision 검사 구현. 신규/회귀 Node21+163, Chromium 모의4, 총188, JS 문법33 통과. SQL 초안 미적용, 실제 운영 UI/PC 미검증.
- 미완성: 카페24 자동 취소 조회 및 취소/부분취소 영구 이력·재고 부족 보정, 승인 이후 실제 챙김 수량 변경 및 미출고 재계산/정산 연동, 모든 중단 복구 경계 검증, 공통 달력 SQL 및 현장 동기화. V48/V49/V52 기존 장부 가드 우회 금지. 운영판 배포하지 않음; DB 운영 자료 및 설정 미변경. 개발자료 88_STAGE11_DEV_CANDIDATE_NOT_FOR_INSTALL.zip (656115 bytes, SHA256 fe06b4c38bbde0c874dcabd79e759ad068ef3dc1861eb118390c73bb4ec995b0) 소스/시험/SQL rollback 초안, CMD 설치본 아님. 실제 발행은 위 미완성 검증 후만 진행. 기존 최신 운영판 0.90.56 유지.


## 2026-12-17 — 대시보드 자동추적 설정 선반영
- 사용자 재요청에 따라 대시보드 2026.12.17_1 실제 main 반영(commit 648f6bd4871848cc2b30e1daed2b9d033ae47ff7), Vercel commit status success 확인. 기존 88커머스 자동화 화면 상단에 최고관리자용 시작/종료/주기(5/10/15/30/45/60/90/120분), 사용 여부, 평일 예정 횟수, 설정 저장/조회 추가. 운영 PREPARE0.90.56에는 설정 미적용 안내를 명시적으로 표시. 실제 로그인 화면/사용자 권한으로 저장 버튼 실행은 미검증.
- public.commerce_tracking_settings_v57 별도 설정 테이블, RLS 최고관리자만 SELECT/UPDATE, 수정 가능 컬럼 제한 및 revision trigger, 기본값 기존 주기 보존 00:00~24:00/15분/사용. 정상 30분 변경과 stale revision 거부는 rollback fixture 검증, 실제 설정 R1/15분 유지. 기존 주문/재고/송장 테이블과 기존 guard 미변경. 향후 호환 installer와 공식 공휴일 정책 연동 시 이 테이블의 사용자 설정을 읽어야 하며 초기화 금지. 기존 11단계 개발 후보/정식 발행 보류 유지.


## 2026-12-17 — V0.90.57 자동추적 실연동 및 재검사 (11-4/11-6 우선 발행)
- 사용자 지시: 대시보드 설정이 실제 추적에 연동되어야 함. 저장된 R2 12:00~18:00 /30분/사용 유지. 기존 0.90.56이 읽지 못하던 설정을 Chrome tracking.js alarm/watchdog와 Windows native tracking-task.ps1/tracking-wake.ps1에서 동일 서버 설정으로 조회하도록 수정. 공통 정책 인증 RPC/범위 제한 capability/read/ack 및 관리자 PC 상태 RLS 별도 테이블 적용. 개인 주문/재고 데이터 및 설정값 변경하지 않음. 자동 추적은 한국시간 설정 범위, 주말/공휴일 차단 및 달력/설정 조회 실패 보류. 미처리 없음은 조회 생략. 로젠 신규 전송 전 로컬·공통 추적 사용 및 SHIPPING 설치 사전 확인. 수동 복구는 별도 명시 실행. 열려 있는 PC는 약 1분마다 정책 확인, 닫힌 Chrome은 Windows 작업에서 정책 확인 후 허용 구간만 실행. 실제 Windows/Chrome 및 공휴일 사이트 현장 테스트 미완료.
- 실제 release52 R44 PREPARE0.90.57 SHIPPING0.46.10, 898379 bytes SHA256 93cddb8c13451400884bfd904c876be089cda50a21a39d5762febeadb939602e. 서버 재조회 실제 크기/해시 일치. 61 CRC/57 체크섬, 변경9개/동일52개. 이전 누락 신고 tracking-wake-hidden.js는 ZIP 원본 포함(889 bytes), PC 설치 문제 현장 재확인 필요. 대시보드 2026.12.17_2 main commit 3c492641319fff9f6934b71ee6a5abeba23cef63, Vercel success 확인. 최근 7분 PC 보고 revision 매칭, 이전 R 및 native_error, 다음 보고된 예약 시각 표시. 보고 없는 PC에 적용 완료 표시 금지. 사용자 현장 로그인/클릭 및 실제 PC 보고는 미검증(조회 시 보고 0대).
- 실제 회귀 로그 PASS164개, 자동추적 신규16개, 브라우저 출력8개, 대시보드 상태표시 함수5개, JS 전체 문법검사 통과. 실제 Cafe24/Logen/프린터/Windows 스케줄러는 모의시험으로 대체했으며 현장 결과와 구분. 기존 11단계 후보는 정식 설치본 아님. 11-1 로젠 미등록 이월의 안전 복구, 11-2 취소/부분취소 및 재고 정산, 11-3 승인 후 실제 챙김 수량 보정, 11-5 전체 주문 준비·이월·출고일 서버 가드의 토/일/공휴일 통일은 여전히 미완성. 예: carryNextV52가 일요일만 제외하여 금→토 이월 기대 시험이 통과하더라도 최신 사용자 지시와 불일치. 이번 V57은 자동추적 정책 우선 발행이며 11단계 전체 완료가 아니다. 기존 데이터 및 과거 취소 주문3건 임의 수정 금지, 혼용 금지. 다른 PC에서도 같은 버전 및 R2 실제 수신 확인. 운영 snapshot은 사용자 작업으로 revision501→505 관찰, 이번 작업에서는 snapshot에 쓰기 하지 않음.


## 2026-12-17 — 예약 전체/추가 자동화 V0.90.58
- 사용자 승인: 보통 첫 전체 자동화만 예약하고 이후 추가 주문 수동 실행. 추가 예약 최대8개, 최초 시간 전체/이후 추가 또는 수집·대조 전용, 기존 재고·인쇄 확인 유지. 설정은 기존 추적 R2 12:00~18:00/30분과 별도. 새 예약 설정 R1 disabled, 12:00 한 슬롯, mode full; 운영 예약 활성화는 사용자가 직접 수행. 주말/공휴일 또는 달력 조회 실패 차단, KST 5분 이내만 시작, PC 전원/로그인 필요. 실행 실패/확인 취소 후 같은 날짜 슬롯 자동 재시도 금지.
- 실제 변경: tracking.js reservationTickV58 + existing watchdog/startup, policy read/ack 및 authenticated claim/start/ended/blocked SQL, panel.js 기존 consumeAutoLaunch/runAll 재사용, 수집 전용 인쇄·전송 차단, 예약 수집 후 명시 확인 및 기존 인쇄 승인, 인쇄/로젠 전송 직전 날짜/연결 재검증, shared_bridge 예약은 기존 유효 lease 및 hash 기준만 재사용·자동 탈취 금지, shared_external/background 중복 요청 차단. native tracking-task/wake 동일 공통 정책 읽기, 추적 대기 주문이 없어도 예약 확인용 task 유지, Windows Chrome 닫힘 시 허용 슬롯에만 실행. 서버 claim PK(store,workday,slot)으로 동일 예약 여러 PC 중복 방지, 예약 시작은 기존 연결 PC만. 수동 작업은 기존 시스템의 송장/재고 중복 보호에 의존; 다른 PC 수동 인수 경합/실제 Windows는 미검증.
- 신규 public.commerce_reservation_settings_v58/runs_v58/pc_v58 RLS 관리자, revision 보호, restricted capability read/ack, authenticated transitions. 별도 설정 및 합성 SQL fixture만 쓰기, 운영 주문/재고 snapshot 수정 없음(revision505/history5 확인). R1 disabled, 실제 예약 실행 및 수신 보고 0대. 대시보드 2026.12.17_3 main commit 8ff00b2bc5ffac2b8be517a33f6dccdbdc57be90 Vercel success. PC 수신/실행기록/다음 평일 예상 슬롯(공휴일·PC 확인 전), 실제 수신과 실제 출고 구분. 최신 설치본 release53 R45 PREPARE0.90.58 SHIPPING0.46.10, 910399 bytes SHA256 f3e632752690bedec196f1276f9745fb3006c2b7308e3a389d389e8d108c82c1 실제 서버 bytes/hash 동일. 61 CRC/57 checksums, 11개 변경/50개 동일, JS node --check 통과. 기존 164개 회귀, 기존 추적16, 신규 예약21, runAll 예약 모의8, 브라우저 출력8, 대시보드 함수6, 실제 서버 전이 복제 임시테이블 시험9 통과. 현장 Windows/Cafe24/Logen/프린터/관리자 화면 저장 버튼/실제 다중PC 미검증. 공휴일 원자료 연결 실패 시 예약 차단. 기존 11-1/2/3/5(미등록 이월복구/취소정산/승인 후 수량보정/일반 수동 전체 출하일 및 서버 가드 통일) 여전히 미완성; V58 예약 실행에만 휴일 통일, 해당 기능 완료 아님. 기존 V57 인수인계 원본 보존. 모든 PC 동일 버전, 운영 설정 수신 확인 후 활성화 권장.


## 2026-12-17 — PREPARE V0.90.62 / SHIPPING V0.46.10
- 미출고 판정: 확정된 자동/수동 챙김 계획을 포장 미리보기 배정에 포함. 이월 우선 배정 유지, 실제 입고·출고 정산 및 중복 방지 게이트는 유지. 실제 부족·미확인·수동 미출고는 계속 보호.
- 예약 실행: Windows 예약 조회 우선, 등록된 Chrome 프로필의 일반 창 실행, Native 등록 single-flight 및 반복 marker 교체의 null 문자열 처리 개선, 작업 등록/런처 로컬 진단 추가. 예약 진입 창은 실패 시 유지, 실제 PREPARE 패널 연결 확인 후 닫기. 기존 native_error의 Windows 현장 원인은 아직 미확정.
- 검증: ZIP 62개 CRC/58개 SHA, 10개 변경·52개 동일, SHIPPING 전체 및 설치기 동일, JS 구문 및 모의 테스트 20개 통과. 실제 Windows/Chrome/Cafe24/로젠/프린터는 미검증.
- 14:42 KST 비공개 서버 신규 발행, 별도 저장 바이트 SHA-256 및 크기·최신 버전 재조회 일치. 기존 설치본 및 운영 주문·재고·송장·예약 설정 보존. 서버 작업일지에 반영. 대시보드 빌드는 변경하지 않음. 다음 현장 검증: 설치·Native 등록 상태·Chrome 종료 상태 예약 claim/start 및 미출고 미리보기.

## 2026-12-17 — 5단계 개발 1단계 기준본 분석
- 최신 비공개 설치본 PREPARE V0.90.70 / SHIPPING V0.46.12 및 웹 2026.12.17_5 확인. 첨부 원본과 실제 서버 저장 바이트 SHA-256, 내장 설치 무결성 및 JavaScript 구문 대조 통과.
- 실제 기준 JS의 격리 테스트에서 별도 실제 챙김 확인 없이는 자동 입고가 되지 않는 동작과 최대 출고 건수 배정이 접수순 요구를 위반하는 반례 재현. 확인 후 잔여 및 반복 차감 방지 기준 테스트 통과.
- 서버 저장/재고/부족/이월 보호 함수 및 트리거 조회, 기존 기록에 대한 읽기 검사 완료 범위는 비공개 서버 인수인계 작업일지에 기록. 이전 정상 이력·실재고·발행본 불변. 별도 확인 폐지, 입고 차분 및 멱등성, 입고 후 포장 중복 합산 방지가 다음 수정 경계.
- 단계 1 분석 진행 기록이며 설치본·운영 소스·DB 업무자료 수정 및 신규 발행 없음. 과거 실물 대조, 신규 후보의 서버 호환성 및 실제 Windows/Chrome/Cafe24/로젠/인쇄 검증은 미완료. 독립 안전성 검증 전 V0.90.71 발행 금지.

## 2026-12-17 — 2단계 V71 자동 입고 격리 후보 개발 착수
- 기존 V70 재고 및 송장 차감 함수를 재사용하는 신규 입고 거래 후보 작성. 최초 확정 전량, 동일 거래 재실행, 차분, 반납 및 음수 방지, 직접 수정 보호, 분수 수량, 배정 이중 합산 방지 격리 단언 28개 통과.
- 최종 확정과 로젠 재등록/재수집 경로 분리 필요. 실제 업무 화면, 이월, 다중 PC와 서버 연계 미완료. 실제 서버 보호 함수 복사 JSON 검증 결과 신규 거래 이력 삭제 차단이 미구현이므로 발행 보류. 운영 자료와 기존 발행본은 변경하지 않음.
- 비공개 서버 인수인계 작업일지에 상세 검증과 미완료 사항 기록. 개발 전용 후보는 별도 보관, 설치본이 아님. 내부 소스 및 자료를 공개 저장소에 올리지 않음.

## 2026-12-17 — 2단계 V71 서버 원장 보호 및 일반 승인 연결 후보
- 기존 격리 후보 28단언 재검증. 신규 원장 보호 SQL을 실제 DB의 읽기 전용 SELECT 및 복사 JSON으로 13사례 검사하여 기대 허용/거부 결과 일치. 기존 원장 변경/삭제, 신규 무원장 배치, 잘못된 수량 차분/실재고 변경 차단 후보.
- 일반 신규 자동화의 최종 승인 호출 및 입고 저장·응답 확인·재시도 보호, 배정용 중복 합산 방지 연결 패치 작성. 수정된 실제 함수 및 기존 재고/송장 코드, 모의 Chrome 환경 23단언 통과. 변경 후보 JS 구문 정상.
- 신규 서버 함수/트리거 미설치. 수기·이월/혼합·확정 후 편집·통합 재고·재계산/재출력·인쇄 실패 복구·구버전 프로토콜 및 실제 다중 PC 검증 미완료. 단계 2 미완료, 정식 배포 없음. 운영 코드와 업무자료 불변. 상세 결과/개발 후보 해시는 비공개 서버 인수인계에 기록.

## 2026-12-17 — 2단계 V71 확정량 차분 편집 및 이월 전용 승인 후보
- 기존 승인 준비량 원본과 현재 실재고를 분리하는 재계산 보호, 기존 준비량 편집창의 확정 이후 차분 저장 후보를 작성. 실제 함수와 모의 저장/응답 27단언 통과.
- 이월 전용 최종 승인 경로에 날짜/불변 주문 범위 기반 중복 방지 입고 후보 연결. 기존 이월 함수 재사용 15단언 통과. 기존 차감/미정산 및 겹친 범위 보호. 공식 원본에 누적 패치 재적용 및 이전 테스트 포함 93 JS 단언, 구문 검사 통과.
- 수기 출력과 기존 일괄 차감 경로, 이월 신규 원장 서버 검증, 혼합/전량 보류, 통합재고, 인쇄 실패 복구, 실제 서버/PC 통합 검증은 미완료. 서버 보호 함수 미설치. 정식 설치본·운영 업무자료 변경 없음, 배포 보류. 상세 검증·실패·후보 해시는 비공개 작업일지 기록.

## 2026-12-17 — 2단계 V71 수기·혼합 승인 및 이월 범위 보호 후보
- 일반 신규 승인과 수기 최종 승인 연결 후보(송장 성공 전 차감 없음), 기존 이월의 불변 배치 근거가 있는 일부 혼합 범위 입고 후보를 추가. 신규/이월 공통 SKU 한 번 입고, 기존 주문 중복 등록 차단. 모의 Chrome과 실제 V70 송장 재고 함수 추가 27단언, 전체 중복 제외 120개 단언 범위(143개 실행) 통과. 기준 원본 재추출/패치 재적용 및 JS 구문 3개 통과, SHIPPING/native/설치기 원본 동일.
- 신규 이월 범위 보호 SQL 읽기 전용 16사례 기대 결과 일치, 최초 별칭 구문 오류 수정. 기존 일반/차분 수량 guard와 이월 전용 형식 통합 및 미등록 이월/전량보류/혼합편집/별칭/인쇄 실패/실제 수기 추적·다중 PC 검증 미완료. 운영 함수 미설치, 정식 발행 없음. 운영 자료 보존 재조회, 비공개 서버 작업일지 상세 기록. 3단계 미착수.

## 2026-12-17 — 2단계 V71 기존 부족 재고 충당 호환 보호 후보
- 실제 기존 부족 재고 배정/충당 함수와 V71 원장 보존 격리 테스트 13단언 통과. 기존 143회 재실행 포함 156회(중복 제외 133), JS 구문 3개 통과.
- 신규 원장 이후 단독 기존 부족 충당 거래를 별도 검증하는 SQL 후보 작성. 기존 서버 V48/V49/V52의 정상 복사 사례 통과, 신규 보호 SQL 16사례 판정 일치. 정확한 기존 재고 감소·부족 상환, 기존 주문/송장/원장 보존, 이월 완료 근거를 검사하며 입고와 구분. 기존 보호를 대체하지 않음.
- 전체 통합 재현 SQL 및 롤백 전용 wrapper는 갱신했으나 실제 서버 트리거/RPC 적용·전체 통합 실행, 신규와 복구 동시 처리, 다중 PC 및 현장 검증은 미완료. 정식 발행 없음. 운영 자료와 기존 릴리스 보존 재조회. 상세 결과는 비공개 서버 작업일지 #150.

## 2026-12-17 — 2단계 안전 보완 및 3단계 주문순 배정 별도 후보
- V71의 양수 최종 승인에서 입고 대상/등록 범위가 없을 때 명시 중단하는 안전 패치와 0 수량 no-op 보존 검증. 기존 156 JS 단언 재실행. 전량 보류 실제 입고 및 기존 미정산 혼합 경로 해결은 미완료. 서버 보호 함수 통합 및 실제 PC 검증 전 V71 발행 보류.
- 사용자 요청에 따라 별도 V72 개발 패치 작성: 주문번호 기준 전량 충족 배정, 부족 묶음 skip, 합배송 원자성, 수동 보류 유지, 부족 수동 해제 차단, 미차감/무부족 이월의 전량 배정과 신규 잔량 연결. 과거 차감/부족 이월은 기존 V54 복구 유지(해당 FIFO 미완료). V71 입고 후 이월 표시 이중 합산 방지. 642단언 통과(600 고정 난수 참조 비교 포함); 예시 8/1·3·1·5·2 및 다음 준비4, 일요일, 취소, 분수 검증. 실제 접수시각/업무 UI/서버/수동 보류 확보 영속화 미검증.
- 공식 원본 새 추출 및 순차 패치 재현, JS 구문 3개 통과. 원본 61파일 중 58 동일, SHIPPING/native/설치기 동일. 운영 자료와 정식 릴리스 변경 없음. V71/V72 배포 보류, 4단계 미착수. 상세 인수인계는 비공개 서버 #151, #152.

## 2026-12-17 — 3단계 사용자 수동 출고 우선권 및 승인 보존
- 자동 FIFO는 추천, 사용자 체크/해제 우선, 전량 충족 및 합배송 원자성, 부족 시 최종 승인 차단. 부족 수동 해제 요청을 보존하여 다른 주문 보류/재고 확보 후 재적용. 승인된 체크를 재출력에 유지하고 동일 작업 저장 자료 변경 시 덮어쓰기 방지. 실제 함수/모의 저장소 46단언, 기존 642 및 156단언 재실행 통과. 별도 V72 패치 재적용 검증.
- V71 전량 배송보류 양수 및 기존 미정산 혼합 경로의 기능 미완료 재현, V71/V72 정식 배포 보류. 다중 PC/서버 보호/현장 검증 미완료. 별도 운영 재고 변경이 있어 최신 운영 리비전 재확인 필요; 개발로 운영 자료를 수정하거나 복원하지 않음. 상세 인수인계는 비공개 서버 #153.

## 2026-12-17 — 4단계 송장 차감 안전 후보
- 기존 실제 차감 함수에서 합성 중복 주문 등록의 임의 배치 차감, 직접수정/성공 시각 일치 시 자동 count-covered 처리 재현(기준 34단언). 신규 보호로 해당 주문 보류, 무관 정상 주문 처리 유지. 후보 invoice_stock_v47.js 한 파일 수정, 38단언 및 기존 자동 입고/이월/FIFO/수동 변경 회귀 통과.
- 실제 서버 읽기 전용 검증에서 현재 등록 13건, 성공 10건, 성공 미차감/중복/송장 불일치/음수 없음. 운영 자료 및 기존 발행 유지. V71/V72 미완료 조건 및 과거 실물 대사/증빙 정정/현장 통합검증 남음. V73 사전 후보 미배포, V74 미착수. 상세 서버 인수인계 #154.

## 2026-12-17 — 5단계 통합검증 및 미출고 인쇄 강조 후보
- 사용자 요청에 따라 체크된 미출고 인쇄 표시 10→18px 및 굵은 빨간 테두리. 체크 해제 기존 크기 복귀, 합배송/상품/수량/배정 로직/기존 보관 PDF 유지. 실제 인쇄 함수 및 합성 주문을 사용한 Chromium A4 PDF 전후 렌더, 체크/합배송 동기화/표 경계 검증 통과. 현장 Native 프린터 미검증.
- 기존 4개 후보 보호 SQL 동시 평가 통합 재현 쿼리 원문을 실제 Supabase 읽기 전용으로 실행, 26/26 기대 결과 일치. 신규 트리거/RPC 설치 없음. 누적 JS 회귀 및 전체 구문 검사 통과, 공식 원본에서 순차 패치 재현 일치, SHIPPING/Native/설치기 보존.
- 전량 배송보류 양수 입고 및 기존 미정산 혼합 입고 기능 미완료 재현. 기존 다른 예외/서버·다중 PC·현장 검증 남아 V71~V74 발행 보류. 개발 자료 및 상세 결과 비공개 서버 인수인계 기록. 운영 업무자료 변경 없음.


## 2026-12-18 — 88커머스 자동화 관리 대시보드 정리 (2026.12.18_1)
- 사용자 정정: PC에서 작업 중인 PREPARE V0.90.76 / SHIPPING V0.46.12가 최신 개발 작업본이며 사용량 한도로 중단. 공식 서버 다운로드는 PREPARE V0.90.70 / SHIPPING V0.46.12 (실제 서버 및 첨부 SHA 확인). 이번 변경은 웹 대시보드 UI만, 설치본 등록/업데이트나 사업 로직 수정 요청으로 해석하지 않음.
- 서버 실조회: 12/18 11:04 예약 ended (실제 출고 완료 의미 아님), 10:42 blocked. V76 현장검증과 정식 발행은 별도 진행.
- index.html 화면: 현재 작업·송장 추적 대기·실행 PC 버전의 실시간 요약, 전체/추가 실행 상단, 다운로드 및 인수인계 버튼, 예약/추적 설정 나란히, 오래된 지원버전 안내와 진단/실행 이력은 접기. 정식 배포본과 실행 버전 차이는 구분하되 강제 다운그레이드 유도 제거. 오류/실행 원문과 기존 관리 기능은 보존. 실제 PREPARE/SHIPPING ZIP과 주문/재고/송장/예약 저장 및 권한 로직 무변경.
- 검증: 전체 inline JS node --check, 기존 DOM ID/onclick/onchange 유지, 동적 예약·추적 ID 유지, 요약 4개 모의 상태 테스트, 자동실행·설치본 다운로드·보관함·journal·예약/추적 load/save 원본 일치. 로컬 Chromium 바이너리 누락으로 실제 화면 렌더링 및 브라우저 클릭 회귀 미검증. GitHub branch commerce/dashboard-20261218-compact, UI commit d739b409fe700cd795c4727a9b07328fc49626fa.
- 배포는 main 반영 및 Vercel 상태 별도 확인. Windows 확장 재설치 필요 없음. 실제 관리자 화면에서 새로고침 후 레이아웃/실행 버튼 확인 필요.


## 2026-12-18 — 업무 중심 대시보드 재구성 및 최신 통합 설치본 0.90.76 발행
- 사용자 지적: 2026.12.18_1 화면이 여전히 정보가 과다하고 전체적으로 공간 낭비, PC PREPARE V0.90.76 사용 중인데 다운로드 0.90.70. 사용자 명시 요청에 따라 0.90.76 실제 설치본 발행 및 대시보드만 개선.
- 기존 Library 원본 및 디스크 SHA 89f245ca31e66b1df71c8d03e65faa72f8b4da689962830ba47272f8675c342d, 427554 bytes, 원본 field test ZIP 바이트 그대로 정식 다운로드 파일명 88_COMMERCE_UNIFIED_PREPARE09076_SHIPPING04612.zip. 파일 64 entries/59 checksums, installer script와 SHIPPING 15파일 0.90.70 원본 동일. 이전 발행용 도구의 동적 설치 스크립트 hash pin이 이전판이므로 운영 0.90.70과 실제 동일한 스크립트 hash를 검증기 세션에 추가해 검증(패키지 변경 없음). Supabase 기존 private payload/발행 테이블 단일 guarded transaction, 이전 0.90.70 보존, 서버 저장 bytes 427554 및 SHA 정확히 일치 확인. 실제 Edge fallback source에서 같은 비공개 payload·발행 목록·SHA를 확인하는 다운로드 경로 확인. 사용자 PC 실제 브라우저 다운로드는 별도 검증. V76 현장 전체 자동화 완료로 단정하지 않음.
- 대시보드 2026.12.18_2: 자동화 화면에서만 월선택/일반 88커머스 배너 숨김. 단일 상태·실행 패널, 실제 작업/추적/PC 버전 요약, 핵심 버튼 한 줄, 저장된 예약·추적 설정 요약 및 설정/기록 접기, 파일 다운로드 가로 한 줄, 관리/진단/개발 기록 단일 접기. 정상 발행 조회 완료 반복 문구 숨김, 오류는 계속 표시. 타 모듈과 기존 업무 동작, 운영 주문/실재고/송장/설정, 서버 DB 구조 및 확장 payload 변형 없음. 저장 시 기존 CAS revision, 승인 게이트, 조회/타이머 유지.
- 검증: node 전체 inline JS, DOM 기존 IDs/onclick/onchange/ontoggle 보존, 실제 동적 설정 mount/load/save 모의 DOM+DB(CAS rev16/7, 예약 추가·추적 주기 변경), 실제 runtime 일치·연결 오류 요약, 두 동적 설정 폼의 닫힌 details 및 외부 요약 구조 passed. 실제 운영 로그인 화면은 browser에서 2026.12.18_1 관측, 인증 없고 로컬 Chromium 바이너리가 없어 2026.12.18_2 로그인 후 실제 화면 렌더링 미확인. UI commit db3ae427bc09c674ebb72d5734187b608d5de57e. 현장 테스트 및 사용자 PC 실제 다운로드 여부는 별도 기록.

## 2026-12-18 — 자동 추적 직후 로젠 브라우저 이탈 경고 현장 보고
- 현장: V0.90.76 / SHIPPING V0.46.12에서 자동 조회 후 Chrome 사이트 이탈 보호창. 실제 공개 배포 ZIP의 tracking.js 확인: 자체 생성한 로젠 main URL 탭을 결과 처리/최종 저장 후 chrome.tabs.remove 호출. 기존 V0.90.70 동일; 활성/사용자 편집 여부 확인 없음. 기존 탭은 정리 대상으로 등록하지 않음. 현장 호출 및 종료 여부 미확인.
- 조회 시작/직전 확인 필요 결과 서버 보고 존재, 해당 회차 최종 보고 미확인. 강제 나가기 승인하지 말고 취소, 조회 전용 탭을 재사용하도록 수정 제안. 사용자 승인 및 Windows/Chrome 현장 검증 대기. 코드 및 운영 데이터 변경 없음.
- 서버 journal 기록 확인. 문서 기록만 갱신; 신규 설치본 미배포.

## 2026-12-18 — PREPARE V0.90.77 / SHIPPING V0.46.12 (자동 조회 시 로젠 탭 유지)
- 요청: 자동 조회 종료 뒤 Chrome 사이트 이탈 경고 수정 후 배포. 기준 서버 V0.90.76의 exact ZIP, tracking.js 자체 생성 로젠 탭 종료 제거. 기존 탭 재사용, 없는 경우만 새 탭 생성. 보호창 강제 처리 없음. 성공/실패 시 탭 유지. 주문·재고·예약·SHIPPING 코드 변경 없음.
- 검증: V76 모의 탭 닫기 재현; 실제 수정 함수 반복 조회, 기존 탭, 조회 실패, 저장 실패, 출력완료→SHIPPING 테스트 통과; 예약 보호 8 시나리오, FIFO 13 assertions, RPC ACK 15 시나리오 및 전체 JS 구문, ZIP CRC/checksums 통과. 설치 스크립트/SHIPPING 전체 동일.
- 14:41 KST private server full installer published. Independent server byte count and hash match the candidate; older releases retained. Current dashboard 2026.12.18_2 automatically selects new release without web version change. Server journal #177. Actual Windows installation and Logen live tracking follow-up remain unverified.

## 2026-12-18 — 주문 및 출력 미리보기 / 당일 준비 리스트 기준 재고 혼용 보고
- V0.90.77 현장: 기존 입고량이 실재고에 포함된 상태에서 동일 작업 재편집 시 0 준비량으로 계산되어 기존 품목이 숨김 처리되고 새 수동 준비량만 표시되는 현상. 사용자 작업 시작 재고를 원래 값으로 수정하여 전체 리스트가 복구됨. 서버에서 실재고와 확정 입고 이력 유지 확인. 당일 출력과 실제 입고/재고 변경을 분리해야 함.
- 날짜별 미리보기 및 통합 미리보기 별도 표시 경로 확인, 버튼 미작동의 현장 원인 미확인. 동일 작업의 시작 재고와 입고 완료/추가 예정 내역을 구분하는 개선 검토. 데이터·코드·배포 변경 없음; 서버 기록 #178. 운영 현장 검증 및 추가 수정 승인 대기.

## 2026-12-18 — 동일 작업 시작재고 오류 사용자 재확인
- 사용자가 실제 재고가 아닌 동일 작업 시작재고를 최초 값으로 복원했음을 재확인. 입고 반영 후 현재재고가 같은 작업의 시작재고로 다시 사용되어 기존 준비품목 숨김. 최초 기준 유지 및 확정 입고/추가 준비 분리, 다음 신규 작업은 최신 실재고 기준, 차액 중복 방지 필요. 서버 read-only 확인 및 journal #179. 데이터·코드·설치본 변경 없음; 별도 수정과 현장 검증 대기.

## 2026-12-18 — 물품 미이동 상태 재정정
- 사용자는 집계 시점에는 실제 물품이 이동하지 않았다고 확인. 당일 시작재고 0 복구 후 기존 준비량과 추가 아르기닌 함께 정상 출력. 전산 입고 기록을 실물 이동 확인으로 간주하지 않음; 이동예정/실제 이동 및 동일 작업 시작재고를 분리해야 함. 실제 입고 시점 원인 검증 필요. 서버 journal #180; 운영 데이터 및 설치본 변경 없음.

## 2026-12-18 — 통합 PDF 미출고 오표기 확인
- 첨부 3페이지 통합 PDF에서 준비 리스트 정상, 경옥 프리미엄골드 포장 4건만 미출고 체크. 서버의 해당 품목 실제 재고/필요량/예상잔여는 충분하나 confirmedAt가 동일 작업 재편집 중 소실되어 배정 안전검사에서 재고 미확인으로 취급. 확인 표식 보존 및 정확한 재검증 필요; 부족/미확인/수동 미출고 보호 유지. 미리보기 및 시작재고/선입고 보고와 별도 원인으로 기록. #181. 데이터·코드·설치본 변경 없음.


## 2026-12-18 — 미출고 독립 편집 및 당일 작업 정정 제안
- 현장 V0.90.76: 배송보류 해제 저장 후에도 통합 PDF 미출고. 서버 최신 작업 배송보류 true 0. 주문 편집의 배송보류와 PDF 재고 배정 기반 미출고는 별개; 확인 표식 소실 원인은 #181. V77은 추적만 수정하여 동일 주문/출력 로직.
- 소스 확인: 자동화 인쇄 승인에는 packReview 토글 연결, reviewPDF 수동 인쇄 승인에는 해당 인자 없음, PDF 저장은 승인 미리보기 생략. 독립 주문 편집에 미출고 항목 없음. 전체 자동화 없이 주문별 편집에 미출고 체크·해제 추가, 공유 저장값 및 PDF/미리보기 일치, 합배송 단위 및 부족 검사 유지 요청.
- 사용자 누적 내용 기준 해결책 제시: 동일 작업 시작재고 유지, 계획/실제 이동 분리, 추가 준비량 정정 및 실물 확정 시 1회 반영, 재고 확인 표식 보존/재검증, 미출고 저장 상태 공통화 및 확정 작업 정정 이력, 미리보기 연결 복구. 송장/주문 재등록·실제 재고 중복반영 금지. 이번에는 제안만; 코드·업무자료·설치본 변경 없음. 서버 journal #184–186.


## 2026-12-18 — PREPARE V0.90.78 / SHIPPING V0.46.12 당일 준비·미출고·PDF 개선
- 사용자 승인에 따라 V77 원본 기준 private full ZIP 발행. 당일 독립 주문별 포장지시 편집에서 배송보류와 분리된 미출고 체크, 합배송 단위 수동 상태 및 서버 저장, 수동 인쇄 미리보기 연결, 부족·동시 변경 및 기존 이월 취소 보호. 준비량 편집은 실재고를 변경하지 않고 이전 미출고 저장 유지. 동일 작업 입고 이전 시작 재고 복원 및 저장된 충분한 재고 확인정보 복구. 날짜/통합 미리보기 표시 위치 보완. 신규 일반 작업은 계획 등록 시 입고하지 않고 실제 챙김 확인 후 기존 actualReceiptsV69 정산; immutable 주문별 등록 및 송장 성공 차감 보호 유지. 혼합/이월 입고는 실물 이동 명시 확인이 필요(미확인 시 중단). 이전 V75 입고의 소급 정정 및 실제 송장/재고/챙김 이력이 있는 이월 취소, 이미 최종 확정된 원본 수정은 기존 안전 제한을 유지. 실제 과거 재고 대조 및 기존 입고 차이 정정 별도 필요.
- 코드는 panel.js, panel.html, inventory.js, invoice_stock_v47.js, history_print.js, PREPARE manifest 및 배포 문서/무결성. SHIPPING 및 설치기 동일. 업무 운영 자료/DB 구조 변경하지 않음.
- 검증: actual-function synthetic 테스트 V78 (경옥 4건, 시작 0/준비5, 추가 180, 수동 미출고, 신규 receipt 전산 입고 없고 실제 8/계획5, 중복 방지), actual capture ACK/replay, 독립 packing save/carry/cancellation/shortage/stale stock, FIFO 13, 예약/ACK/기존 carry 10+19, 동기화/서버 권한/legacy/승인 출처/전체 JS/ZIP 무결성 통과. 이전 V75 ordinary capture 테스트는 동작 변경으로 V78 테스트로 대체. 기존 carry-only 테스트 통과. 실제 Windows/Chrome/Native PDF 생성/운영 서버 편집은 현장 미검증.
- 16:41 KST 서버 정식 최신 등록, 430492 bytes, SHA256 bd398e57e72f718b6d7b60c3af9344e1bd6909711ea98e954d05e28ce6f0fbc7 독립 재조회 일치. 이전 V77 보존. Dashboard 2026.12.18_2 최신 자동 선택. 서버 journal #190. 기존 설치본 삭제 또는 자동화 재실행 금지; PC 설치 후 최근 작업 불러오기 → 수동 수정 → 통합 미리보기/PDF 확인 권장.


## 2026-12-18 — V0.90.78 현장 설치 파일 잠금
- DIRECT_DOWNLOADS에서 양쪽 디스크 manifest 목표 버전 일치 후 PREPARE native 폴더 파일 잠금으로 실패, ROLLED_BACK_OR_UNCHANGED. V78 설치기 원문 검토: mutable host.json 제외 무결성 검사 후 동일 파일도 staging/backup, Move-Item 폴더 교체 수행. Native Messaging 등 실행 프로세스 잠금 가능, 실제 PID·실패 명령 미확인. 작업 종료 및 Chrome 정상 종료 후 재시도 안내. 향후 동일 파일 검증 후 폴더 교체 생략/잠금 사전 확인 검토. 설치본 변경 없음, 실제 런타임 확인 대기. 비공개 서버 journal #191.


## 2026-12-18 — PREPARE V0.90.79 설치·포장지시 화면 수정
- V78 보고: 직접 압축해제 후 CMD 지연, Chrome 새로고침 시 manifest 경로 소실 및 확장 오류, 이후 수동 서버 재연결, 주문번호 열이 한 글자씩 줄바꿈. V78 ZIP 해시 확인 후 변경. 포장지시 7개 열 colgroup 고정, 주문/수령인 16%, 표 최소 1020px·가로 스크롤·헤더 고정. 미출고 체크 로직 유지.
- direct Downloads 기존 파일 무결성 확인 후 폴더 교체 생략; 별도 폴더 추출 시 변경 파일 백업/원자 교체(manifest 마지막), 새 설치만 폴더 이동. 설정 백업 복원, 기존 경로 유지, 런타임 확인 대기 65→22초. 직접 압축 해제 이전 상태는 CMD 복원 불가. 서버 동기화 중 이전 renew 상태 반영 방지, 동시 실행 안전 규칙 유지.
- V78 독립 미출고·실물챙김·재고 테스트 3종, JS 문법, 정적 7열/너비, CRC 및 해시 확인. Linux 환경에서 Windows PowerShell/Chrome 실제 화면 및 자동 연결은 미검증. 업무 자료 및 SHIPPING 변경 없음.
- 16:55 KST 정식 배포, release 69 revision 62, 432245 bytes, SHA256 bc0f9f6e46ed9d3ef595002b88cbc6cf6c09bcb9af6be7f73cc419e926e94eb4 서버 실파일 독립 검증 일치. 이전 V78 보존. 대시보드 다운로드 최신 선택. 현장에서는 별도 폴더 압축 해제 후 CMD 권장, 기존 확장 삭제/재고 초기화 금지.


## 2026-12-18 — PREPARE V0.90.80 / SHIPPING V0.46.13 PDF 저장·자동조회 수정
- V79 현장: 현재 준비 PDF/통합 PDF 저장 반응 없음. 17:20 크롬 창 모두 닫고 추적 예약, 로젠 창 열린 후 인증 미확인으로 17:25 실패·자동 재시도 표시, 17:27 다시 로젠 조회 이후 Cafe24 promotion 동의 페이지 진입. 실제 로그인 실패 원인은 현장 미확인, 새로 열린 로젠 탭의 비활성/초기 자동완성 및 조회 deadline(50초)보다 로그인 대기(60초)가 길어 후속 메뉴 확인 시간이 부족한 코드 확인.
- PDF 저장 전용 native action으로 인쇄 승인 및 로컬 XLSX 존재 조건 분리, 기존 PC 경로는 출력 폴더 힌트로만 사용/실제 없는 경우 현재 Downloads, 출력 폴더와 오류는 버튼 아래 및 오류 알림. 확인된 미출고와 부족/확정 원본 보호 유지, 주문·재고·송장 전송 변경 없음. 기존 실물 인쇄/자동화 native action 유지.
- 로젠 신규 탭 foreground, 로그인 시 포커스 재확인(제한), 실제 자동완성 입력란 2회까지 활성화, 로그인 제출 1회·인증 완료 확인, 새 50초 조회 화면 제한시간. Windows wake와 공통 정책은 유지. SHIPPING 확인 전용 과거 저널에 대해 불필요한 카페24 로그인 생략 및 재전송 금지 유지. 신규 처리 중 exact 프로모션 redirect에서 새 배송준비중 탭 생성 후 해당 프로모션 탭만 닫기, 최대 1회, 수신 동의 안 함. 일반 수동 카페24 경로도 동일 URL 우회. 기존 배송준비중 재조회 및 입력 확인 유지.
- 검증: 실제 V80 소스 함수 VM(PDF 두 종류, native 실패, 체크 변경 보호, 프로모션 닫기/재연결·반복 차단·기존 목록 reload·확인 전용 브라우저 없음, cold-start foreground·65초 로그인 후 조회·포커스/단일 제출), FIFO/sync/server authority/ACK/예약/승인 출처/carry-only 회귀, 모든 JS 문법 및 ZIP CRC/manifest/해시. Windows PowerShell Native 실행, 실제 Chrome 자동완성 및 로젠/Cafe24 로그인, PDF 생성 실물 검증 미실시. 사용자 운영 데이터 및 예약 정책 변경 없음.
- 17:34 KST 비공개 최신 정식 배포 및 재조회: release 70 revision 63, 435835 bytes, SHA256 a046f315fd69302f50718321c2cb021fd0af6278f92fdc301bc0b883be7f2eb7 일치. V79 보존. 대시보드 새로고침 후 새 통합 ZIP 다운로드, 기존 확장 삭제/자동화 재실행 불필요.


## 2026-12-18 — PREPARE V0.90.81 좁은 창 로젠 자동 로그인 수정
- 17:41:33 KST 추적 정책 시작 17:42 설정 수신 확인(R12). 17:43:45 Chrome TRACKING_FAILED/AUTH_REQUIRED. 현장 동영상에서 Chrome 자동 기동 후 로젠 로그인 화면 및 자동완성 표시, 좁은 창으로 로그인 버튼 중앙 부분 잘림 확인. V80의 중앙 좌표만 hit-test하는 방식 실패를 동일 형상 DOM fixture에서 재현. Windows wake 자체는 동영상에서 동작했으므로 예약 정책/스케줄러 변경 없음.
- 확인된 공식 로그인 폼에서 필요한 경우 scrollIntoView, 보이는 교집합 좌표 hit-test, 오버레이 및 중복 버튼 차단. 브라우저 주소창 포커스 남아 있을 때 검증된 로그인 입력란 실제 클릭으로 페이지 포커스 복구. 기존 자동완성 값 검증/입력 이벤트, 제출 1회 및 인증 검증 유지. 개인정보 없는 실패 단계 분류 추가. 기존 PDF/미출고/서버/SHIPPING 경로 유지, 주문·재고·예약 설정 변경 없음.
- VM 좌표 fixture(기존 clipped center 재현, 신규 scroll 및 부분 노출 hit-test, 페이지 포커스, 오버레이·중복 차단), V80 및 FIFO/sync/server authority/ACK/예약/승인/carry-only 회귀, 전체 JS 문법, ZIP CRC·해시 통과. 실제 Chromium 테스트는 실행 바이너리 부재로 수행 불가; 실제 Windows/Logen 자동완성·제출 검증 대기.
- 17:47:57 KST 비공개 정식 배포, 서버 최신 ZIP 독립 검증 437066 bytes, SHA256 6a83c7d9a2623e83d62c46e29fa568d11a84dce43b318aeea2b8ead24b50c402 일치. 이전 V80 보존. 서버 journal #195. 대시보드에서 최신 통합 ZIP 선택. 기존 확장 삭제/재고 초기화/전체 실행 불필요.


## 2026-12-18 — PREPARE V0.90.82 상품·재고관리 세로 스크롤
- 목록 높이 제한 및 자체 세로 스크롤 제거. 페이지 세로 스크롤 사용, 좁은 창에서 표 가로 이동 유지, 넓은 창에서 열 제목 고정. 필터의 목록 내부 스크롤 리셋 제거. JS 문법 및 ZIP 무결성 검증 후 비공개 배포. 실제 Chrome 화면은 미검증.


## 2026-12-18 — PREPARE V0.90.83 작업 화면 간소화
- 주문 및 출력의 중복 일괄 실제 챙김 확인 제거. 자동화 탭 실제 챙김·정산 유지. 구형 작업 재고 확정 및 개별 준비 출력은 접기 메뉴, 상품 탭 공통 수량·단위 수정은 보조 메뉴로 이동. 반복 안내 제거. V82 스크롤 유지. JS 문법, 컨트롤 존재 및 ZIP 검증 후 비공개 배포. 실제 Chrome 화면 미검증.


## 2026-12-18 — PREPARE V0.90.84 배송지시 집계 정리
- 작업일 기준으로 당일 저장 작업과 송장 작업의 주문을 중복 제외 집계하고, 로젠 접수일 및 카페24 기록은 별도 표시. 공통 자료 12/18 배송지시 10건(17일 접수 3, 18일 접수 7), 카페24 완료 미대조. 세부 추적은 접기. 집계·ZIP 검증 후 비공개 배포. Windows Chrome 및 카페24 실서비스 확인 미실시.


## 2026.12.19_5 — 대시보드 (0108652a)
- PC·모바일 공통 화면 색상을 월간 스케줄 기준으로 통일. 393px·1440px 정적 Chromium 확인, 운영 HTML 일치. 실기기 로그인 후 개별 메뉴 미검증. 설치본 변경 없음.


## 2026-12-20 — 휴일 주문 준비와 송장 전송 분리
- PREPARE 0.90.85 / SHIPPING 0.46.13. 수동 전체·추가 실행은 주말·공휴일에 카페24 주문 대조 후 기존 준비 문서 및 실제 챙김 확인 경로로 연결. 로젠 업로드·전송은 작업 단계에서 출하일 재확인. 평일 기존 주문 대조·중복 방지 사용. 모의 경로와 ZIP 검증, Windows 실사용 미검증. 운영 주문·재고 미변경.


## 2026-12-20 — 최종 준비 수량 정산 복원
- PREPARE 0.90.86 / SHIPPING 0.46.13. 최종 승인 준비 수량이 정산 등록에서 0으로 남았을 때 기존 작업 재고 기준 및 미반영 여부를 대조하여 정산 대상으로 복원. 최종 출력 뒤 현재 작업의 실물 이동을 한 번 확인하는 경로 추가. 기존 미출고 묶음 차단과 확인된 송장만 차감하는 경로 유지. 모의 24+180=204, 성공 송장 9 차감 후 195, 미출고 및 재시도 중복 차감 방지 검증. 조회 범위 송장 성공 10건 모두 차감, 시도 10건 미차감. 실제 수량과 카페24 확정 여부 미대조 건 및 운영 재고 직접 변경 없음.


## 2026-12-20 — 최종 인쇄 기준 실제 챙김 자동 정산
- PREPARE 0.90.87 / SHIPPING 0.46.13. 최종 통합 인쇄 요청 성공 후 같은 작업의 준비 수량을 추가 확인 없이 기존 서버 정산 경로로 처리. PDF 저장 및 과거 복구 경로는 구분. 동일 작업 재호출 중복 방지와 보류 주문 차감 방지 모의 테스트 통과. 실제 프린터 및 과거 운영 재고 미변경.


## 2026-12-20 — 같은 작업의 최종 통합 인쇄 수량 반영
- PREPARE 0.90.88 / SHIPPING 0.46.13. 승인된 같은 작업의 마지막 통합 인쇄 수량을 기존 입고 총량과 대조하여 차분 저장. 동일 출력 및 별도 주문 작업 보호, 판매 차감 이력 보존, 직접 실사값 충돌·음수 차단. 2시·3시·6시 모의 검증 및 ZIP 검증. Windows 실물 인쇄 미검증, 운영 재고 소급 수정 없음.


## 2026-12-20 — 판매 옵션 공통 재고 연결
- PREPARE 0.90.89 / SHIPPING 0.46.13. 확인된 두뇌엔 포스파티딜세린 300mg 판매명과 묶음 옵션을 공통 30회분 재고로 연결. 다른 함량·규격·혼합 제외. 포장 수량 보존, 기존 잔고 충돌 시 합산 금지 모의 검증. 운영 데이터 직접 변경 및 Windows 현장 검증 없음.


## 2026-12-20 — 프리미엄 5.0 재고 연결
- PREPARE 0.90.90 / SHIPPING 0.46.13. 프리미엄 5.0 프로바이오틱스 60개입 단품과 60개입 2통 패키지 공통 재고 연결. 해당 상품에서 캡슐·정·C·T 동등 처리. 단품 1통, 패키지 1BOX=2통 확인. 타 규격·구성 분리, 운영 잔고 직접 변경 없음. Windows 현장 미검증.


## 2026-12-20 — 주말 로젠 등록 복원
- PREPARE 0.90.91 / SHIPPING 0.46.13. 주말 사용자 실행의 전체·추가 자동화에서 기존 미출력·출력완료 대조 후 로젠 미등록 주문만 오늘 접수로 전송. 주말 송장 출력·카페24 추적 배송처리 및 예약 제한 유지. 공휴일 준비 전용 유지. 전날 미출력 제외 및 일부 등록 중단 모의 검증. 운영 주문 전송 및 Windows 현장 테스트 없음.


## 2026-12-20 — 날짜별 최초·후속 출력본 복원
- PREPARE 0.90.92 / SHIPPING 0.46.13. 날짜별 조회에서 같은 주문의 최초 및 후속 보관 인쇄·PDF를 개별 선택하도록 추가. 모아보기는 회차 원문을 분리하고 수량 미합산. 12/20 최초 16:05 및 16:38 후속 원문 서버 보관 확인. 모의 조회·원문 선택 검증. Windows 실제 재인쇄 및 운영 재고 변경 없음.


## 2026-12-20 — 종이 인쇄 없이 작업 확정
- PREPARE 0.90.93 / SHIPPING 0.46.13. 최초 통합 인쇄 직전 최종 미리보기 및 현재 통합 인쇄 미리보기에 인쇄 없는 확정 추가. 동일 PDF·미출고·서버 재고 로직, 종이 인쇄 옵션만 분리. 비교용 카페24 원본 인쇄도 인쇄 선택 후로 이동. 모의 검증 완료, Windows 실사용 미검증, 운영 데이터 변경 없음.


## 2026-12-20 — 당일 차용·결제 통합 PDF
- PREPARE 0.90.94 / SHIPPING 0.46.13. 당일 통합 PDF 저장에서 확정된 오늘 챙김 수량과 현재 추가·정정을 품목별 분리 및 합산하여 표시. 포장지시서 원문 유지, PDF 저장은 읽기 전용. 더덕배도라지 확정 10·추가 2·합계 12, 같은 작업 교체 및 중복 방지 모의 검증. Windows PDF 출력 미검증, 운영 재고 미변경.
