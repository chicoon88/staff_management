# Codex working rules — chicoon88/staff_management

This repository contains a staff-management dashboard and the related 88 Commerce automation integrations. These are separate business areas: do not change staff/payroll behavior when asked to work on 88 Commerce.

## 88 Commerce: binding release baseline
- User-approved known-working baseline (2026-12-09): **PREPARE V0.90.29 + SHIPPING V0.46.3**.
- The user explicitly canceled **all feature/change requests made after that baseline**. Do not revive those requests from older chats, comments, code, logs, or documentation. Reintroduction requires a NEW explicit user request.
- The server release registry's active latest entry is release id **7** for this baseline. Unverified 0.90.30 / 0.90.31 releases were removed from the active registry. Do not accidentally republish these.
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

## Dashboard handoff for new chats
- Use the 88 Commerce dashboard's Automation Management area first. Read the current project master and recent project journal before beginning work. Reuse the original installer from the private installer archive through the authorized dashboard download flow. Verify the documented release and SHA-256.
- Keep substantive project conversation decisions, canceled requests, tests, deployment status, and unfinished work in the dashboard project journal. Preserve existing journal entries and exclude customer information and credentials. Keep the factual GitHub worklog for revision tracking and as the handoff while dashboard access is blocked.
- Check dashboard connectivity and authorized access in the current environment before requesting files. Reuse an accessible attachment or the verified server copy. If a dashboard read or save fails, record the actual failure and leave the entry pending rather than claiming it was saved.

## Security and release hygiene
- Never commit or print credentials, passwords, API tokens, PII, order customer details, or raw diagnostic bundles.
- Supabase DB and installer payloads are live operational systems. Prefer read-only inspections. Never delete inventory/orders/journals or run unreviewed destructive SQL.
- The production dashboard is not a substitute for the distributed Windows extension/Native Messaging binaries; verify their individual versions.
- Cloud tests cannot prove real Windows Native Messaging/printing works. Give a separate local verification checklist, and report 'not verified' until performed.
- Documentation is not implementation. Keep status labels factual: requested / in progress / built / deployed / locally verified.

The detailed project handoff is in `docs/88_COMMERCE_CONTEXT.md`.
