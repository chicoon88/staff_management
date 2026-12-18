# Codex working rules — chicoon88/staff_management

This repository contains a staff-management dashboard and the related 88 Commerce automation integrations. These are separate business areas: do not change staff/payroll behavior when asked to work on 88 Commerce.

## 새 채팅 — 서버 기준으로 이어서 작업
- [서버 인수인계 절차](docs/88_SERVER_HANDOFF.md)를 먼저 따른다. GitHub main과 승인된 Supabase의 최신 기준 문서·작업기록·배포본을 직접 조회한다. 사용자의 ZIP 두 개 첨부는 필요 없다.
- 아래의 예전 버전·release 7 언급은 롤백 이력이다. 현재 기준은 매 작업 시작 때 조회한 정식 최신 배포본이다. 설치 소스가 필요할 때만 비공개 서버에서 직접 복원하고 크기·SHA-256을 검증한다.

## 88 Commerce: historical rollback baseline
- User-approved known-working baseline (2026-12-09): **PREPARE V0.90.29 + SHIPPING V0.46.3**.
- The user explicitly canceled **all feature/change requests made after that baseline**. Do not revive those requests from older chats, comments, code, logs, or documentation. Reintroduction requires a NEW explicit user request.
- The original known-working baseline is preserved as release id **7**; query the actual latest release registry and the most recent approved worklog for subsequent explicitly requested releases. Unverified 0.90.30 / 0.90.31 releases were removed from the active registry. Do not accidentally republish these.
- Do not mutate order, shipment, stock, printing, or historical journal data during a code rollback.
- Preserve existing behavior, server data, invoice de-duplication, printing de-duplication, stock consistency, and working installers unless an explicitly requested, demonstrated change requires otherwise.

## For EVERY 88 Commerce Codex task
1. Read `docs/88_COMMERCE_CONTEXT.md` to establish baseline, architecture, and verified versus unverified claims. Read `docs/88_COMMERCE_WORKLOG.md` for the latest handoff.
2. Inspect the relevant code AND original release package before editing. Do not assume the installer ZIP contents are committed as individual GitHub source files.
3. State the exact requested change, expected impacts, and tests. If the request would change working behavior, report that impact before applying it. Keep scope narrow.
4. Work on a branch/PR where practical. Save a rollback point. Do not bump versions or publish installers without a verified build and user authorization for the new release.
5. Distinguish source edits, build success, server publication, PC installation, and real-world Windows/Chrome/Cafe24/Logen verification. NEVER call a function 'implemented/working' on the strength of code or logs alone.
6. After each task, append concise factual notes to `docs/88_COMMERCE_WORKLOG.md`: task, changed files/commit, test command/result, environment limits, pending item, and what is deployed. Update `docs/88_COMMERCE_CONTEXT.md` only if a user-approved baseline or authoritative architecture changes.
7. For a new chat/task, rely on committed docs and exact source revisions, NOT the previous conversation's context window. Request missing access only when essential; never ask the user to repeat documented decisions.

## Security and release hygiene
- Never commit or print credentials, passwords, API tokens, PII, order customer details, or raw diagnostic bundles.
- Supabase DB and installer payloads are live operational systems. Prefer read-only inspections. Never delete inventory/orders/journals or run unreviewed destructive SQL.
- The production dashboard is not a substitute for the distributed Windows extension/Native Messaging binaries; verify their individual versions.
- Cloud tests cannot prove real Windows Native Messaging/printing works. Give a separate local verification checklist, and report 'not verified' until performed.
- Documentation is not implementation. Keep status labels factual: requested / in progress / built / deployed / locally verified.

The detailed project handoff is in `docs/88_COMMERCE_CONTEXT.md`.

## Installer release rule (2026-12-10)
- Every approved release must be a self-contained full installer ZIP for a new PC, partial install, older install, or same-version reinstall; no prerequisite version or patch-only release. Read versions from packaged manifests, preserve data and installed extension IDs, never require manual ID entry, and retain backups/rollback. Chrome's normal first-time Load unpacked approval remains necessary. Do not bypass browser security or claim Windows runtime verification without a real test.


## Full 88 project handoff — user reconfirmed 2026-12-15
- Handoff is for the ENTIRE dashboard, not just 88 Commerce shipping. Include pharmacy staff, schedule, work hours, leave, payroll, employee documents, stores, permissions/audit, commerce sales/purchases/expenses/settlement/Excel/Cafe24, shipping/inventory, home-shopping and shared deployment. Preserve independent business-area behavior.
- A new chat must be able to resume using the handoff without old chats or old attachments. Include actual cumulative requirements, decisions/cancellations, calculation rules, current versions and source references, change history, tests, unresolved issues, and access paths. A list of features or links alone is not sufficient. If historical records cannot be retrieved, explicitly identify the missing material; do not claim complete coverage.
- Maintain all-area records on the server and GitHub after tasks. Include the server master full_project_handoff_scope and all existing records. Never include secrets or personal employee/customer records in the handoff; authorized source data stays on the server.
- Inventory issue (2026-12-15): physical stock remains 998 BOX for 경옥 프리미엄골드 while latest expected remainder is 986 BOX. Server rev399 confirms last inventory finalization on Dec 9; subsequent finalization not found. All-product issue, pending code/root-cause and reconciliation. Expected remainder is calculated from pre-work confirmed stock, required outbound quantity and actual additions; only confirmed physical work can update the stock baseline, once per order. Preserve manual final count, held/cancelled/partial orders, and de-duplication. Do not overwrite actual stock with 986 without reconciliation. No installer release or production stock change for this documentation update.


## Whole dashboard handoff ZIP — 2026-12-15
- User requires one self-contained handoff download from dashboard to resume any project module without prior chats. Maintain the current full-project guide, historical source documents, source map, database structure and ALL-area server journal; update the relevant master and journal after each task, regardless of business area. Preserve superseded requirements with their date and disposition, not as current instructions.
- Dashboard 2026.12.15_2 creates 88_Project_Latest_Handoff.zip on demand for the authorized commerce administrator; actual same-origin deployed index/helper source, full master/journal/history/release records, live source index, latest verified installer and accessible prior/stable packages, manifest. This is not an installer or full operational DB backup. Source snapshots are inert .txt; no raw employee/customer records, credentials, or sessions. If a required master, latest source or latest installer is missing, abort; report unavailable old packages and historical gaps explicitly.
- For a new chat read 00_READ_FIRST.md and 01_CURRENT_HANDOFF.md, then current guide, relevant source and actual server before changing behavior. Do not use old chat dependencies or ask user to repeat preserved rules. Actual authenticated download and fresh-chat rehearsal are required before claiming deletion of every past chat is safe.


## New-chat access and public version policy — 2026-12-15
- At the beginning of a new handoff chat, discover the available GitHub and Supabase integrations and actually verify read access (repo chicoon88/staff_management main, Supabase project gxdimhvslurvniwughrs; store_id=3 for release and project records). Do not assume prior-chat access carries over. A ZIP cannot grant account permissions. If a required integration is missing, check availability/connection and request only the essential user action. Do not claim server work without access or request secrets or bypass authorization.
- Use the current registry and deployed source, not old handoff version numbers. Read 00_READ_FIRST.md and 00_ACCESS_AND_VERSION.md first. Carry out authorized changes directly when tools allow; maintain server and GitHub records across every module.
- User-facing release identity is ONLY actual PREPARE and SHIPPING component versions (and actual dashboard build version). Do not report internal revision or release IDs as user-facing version numbers. Preserve historical originals and internal registry/protocol metadata for verification and rollback. Public download filenames omit the legacy R suffix; underlying stored path remains unchanged.
- Any changed deployed extension/installer package must advance the relevant actual component version; no changed package republished under the same versions. Validate packaged manifests, installer target/version metadata, integrity hashes, server release and actual Chrome runtime. Keep the unchanged component version unchanged. For dashboard/document-only edits, advance only the dashboard build when applicable, not the extensions.


## Cross-platform continuation and per-message work record — 2026-12-15
- The dashboard handoff is portable across ChatGPT, Claude, Claude Code and other authorized agents. Read 00_CROSS_AI_RUNBOOK.md and CLAUDE.md/AGENTS.md in the ZIP. Use official OAuth/app connections or authenticated local GitHub/Supabase CLI; never request pasted tokens, session credentials or service keys. The ZIP does not grant access. Confirm actual tool access and live version before changing anything.
- Every project-related user turn, including questions, decisions, cancellations, confirmations and reports that require no code changes, must have its substantive work content recorded in the authorized server project journal. Report actual recording success or failure; preserve pending local notes when access is unavailable. Preserve request vs result, exact component versions, source changes, tests, deployment, unresolved issues. Do not duplicate raw conversations, personal data or secrets. Keep relevant non-sensitive GitHub worklog in sync.
- The repository is public. Do not put private handoff files, installer packages, server journal contents, credential files or operational data into public GitHub releases or commits. Use the authorized private Supabase publishing path. Existing GitHub release workflow is reference-only until an approved private publication path is verified.
- Installer publisher validation accepts the existing, reviewed manifest-driven install.ps1 by exact SHA-256, not by weakening checks. Other scripts must pass the legacy exact-version validation or be reviewed and explicitly added to the approved verifier set. Preserve ZIP checksum validation, real component-version increment, source verification, private server auth and actual runtime checks. Generated SQL is offline-only until explicitly authorized and reviewed; never execute stale or unverified publication.


## Direct connected editing — user reconfirmed 2026-12-16
- For Claude/Claude Code/ChatGPT, after the first authorized GitHub and Supabase connection, the user should only need to state the requested change in natural language. Read the current main source and live schema directly, make narrow edits with the available repository/database tools, verify and deploy. Never require the user to manually download, edit, upload or replace index.html or run SQL for routine changes that the connected agent can perform. Editing index.html directly in GitHub is allowed; the distinction is no manual file exchange by the user.
- Actual example: pharmacy dashboard 2026.12.16_2, index commit 2cab4061d74f4c3f83e0622298a383e9887008d8, Vercel success, server journal 83. GitHub fetch/update with current blob SHA; Supabase inspect/apply/verify; check deployment status; record remaining real-login tests. Do not reuse this version as latest without re-querying.
- Every authorized change must include the appropriate deployment, current version verification, GitHub worklog and server journal update, and ensure the dashboard's dynamic handoff can include the updated records. Commerce installer changes additionally require publishing the verified full ZIP to the private server registry and checking its hash; dashboard-only work does not bump installer versions. Never claim a browser download or live workflow test not actually performed.
- If Claude's connector is read-only or lacks a required write action, use an authorized Claude Code environment with authenticated GitHub/Supabase tooling or report the exact missing access; never ask for pasted secrets or promise direct edits without tools. Preserve existing data and least privilege.


## Release completion is mandatory — 2026-12-16 user reconfirmed
- Highest priority for every authorized modification: verified build, private server publication (for installer changes), independent server byte-size/SHA-256 and latest-version requery, GitHub/server journal update, and verification that dynamic full-project handoff selects the new exact package and records. Do not require the user to remind you or mark a local ZIP as completed deployment. For a dashboard-only change keep installer versions, verify deployed dashboard and latest handoff data.
- When direct binary transfer is unavailable, use tools/prepare_publish_sql.py --baseline-zip with the exact previous verified ZIP in the handoff. It generates compact SQL reconstructing the exact new bytes from the existing private server payload plus copy/literal instructions. First verify both local ZIPs and baseline registry, then authorize and execute via connected SQL tool; transaction aborts on any baseline/hash/size mismatch or duplicate. Independently requery the new release AND decoded stored bytes. Do not weaken validation or upload the internal ZIP/delta to public GitHub. If transfer genuinely fails, report exact blocker and preserve pending candidate and records; do not substitute manual user upload as routine workflow.
- Canceled orders are not to be automatically reprocessed as a test; actual validation on the next authorized new order. Separate server publication from real Windows/Chrome/Cafe24/Logen workflow confirmation.
