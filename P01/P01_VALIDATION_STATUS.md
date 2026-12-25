# P01 Validation Status

**Validation date:** 24 December 2026
**Project:** AA018 — Purchase Request Routing Intelligence
**Phase:** P01 — Identity and Case Workspace
**Branch:** `p01-identity-case-workspace`
**Accepted P00 base:** `d2be3b794d420e32706e337a0c39e70813ad9118`
**P01 implementation commit:** `3d8a07675aa73ddf61b2e75c64a114066fdd4b51`
**Source status:** The exact tested application commit `3d8a07675aa73ddf61b2e75c64a114066fdd4b51` is published on `p01-identity-case-workspace` and matches the remote branch. The governing source snapshot is `P01/P01_SOURCE_REPOMIX_3d8a076.xml` (68 files; SHA-256 `156F9D8A07E922EC0706C268D7DEC8CF168CAF1DED13A3871D7F8C64CA91E2BD`). The evidence repository is published at commit `f628e17c0c59fa9a08ca70969fa4f1f518384035` on `main`. P01 technical completion has been acknowledged by the reviewer; formal P01 closure and P02 authorization remain pending reviewer confirmation.

## 1. Validation summary

P01 implementation and validation records support technical completion for the implemented scope. The reviewer acknowledged technical completion and recommended PASS WITH ACCEPTED LIMITATIONS, subject to bounded source and evidence reconciliation. The recorded checks are developer-executed validation; independent runtime re-execution is not claimed. Formal P01 closure and P02 authorization remain with the reviewer.

## 2. Reproduced passes

| Check | Result | Evidence |
|---|---|---|
| P01 case workspace tests | PASS | 10 tests passed |
| P00 workflow and graph regression tests | PASS | 17 tests passed |
| Earlier combined targeted backend tests | PASS | 27 tests passed |
| Full backend regression | PASS | 55 tests passed in 1.90 seconds |
| Frontend production build | PASS | `tsc -b` and Vite build succeeded |
| Live API health | PASS | `http://localhost:8010/health` returned healthy |
| Live tenant case-list isolation | PASS | Tenant A returned 4 cases; Tenant B returned 0 |
| Live cross-tenant case detail | PASS | Tenant B received HTTP 404 for a Tenant A case |
| Live role read access | PASS | All six seeded roles received HTTP 200 |
| PostgreSQL referential integrity | PASS | 0 orphan revisions; 0 orphan audit events |
| Live append-only audit protection | PASS | `p01audit001` applied; UPDATE/DELETE trigger verified |
| Runtime audit privileges | PASS | Runtime role has INSERT and SELECT, not UPDATE or DELETE |
| Service transaction rollback | PASS | Intentional test failure left 0 test cases, revisions, and audit events |

## 3. Acceptance status

### P20-V01-01 - Tenant and business-unit isolation
**VALIDATED — tested tenant and business-unit case-workspace isolation**

Verified evidence:
- PostgreSQL-backed testing demonstrated that the same external request ID submitted by two tenants creates independent cases.
- Each tenant retrieved only its own case; cross-tenant case-detail requests returned HTTP 404.
- Live PostgreSQL-backed tenant case-list isolation was demonstrated.
- Live revoked-membership access returned HTTP 403.
- Missing identity/scope headers returned HTTP 401.
- Same-tenant, different-business-unit isolation was previously demonstrated by the FakeDB application test and is now also demonstrated against PostgreSQL.
- Two business units under tenant `v01-tenant-isolation` each created an independent procurement case through the running FastAPI application.
- Unit A's case list excluded Unit B's case; Unit B's case list, before its own case was created, returned no Unit A records.
- Cross-unit detail requests returned HTTP 404 in both directions.
- PostgreSQL confirmed two persisted cases, one evaluation revision per case, and one audit event per case.
- Audit and revision retrieval is bounded by the protected case-detail lookup. Legacy audit and purchase-routing endpoints returned HTTP 404 in tenant mode.

Scope notes:
- No dedicated P01 jobs, search, or export endpoints are registered in the current implementation; endpoint-level isolation for those capabilities is not applicable to the current scope.
- This validation establishes the tested case-workspace isolation behaviour. It does not constitute formal overall P01 acceptance.

Assessment: Tenant and business-unit isolation for the implemented P01 case workspace is validated by API and PostgreSQL-backed evidence. Formal P01 acceptance remains pending.

### P20-V01-02 — Role permissions and separation of duties
**TECHNICAL VALIDATION PASS — FORMAL ACCEPTANCE PENDING**

All six seeded roles successfully read the case list. Existing tests verify that an auditor cannot evaluate a case and that revoked membership is denied.

Remaining:
- Owner-approved role boundaries are documented; deferred review actions remain outside the implemented P01 workflow.
- Bounded maker-checker policy fixtures passed; no production review/approval endpoint is claimed.
- PostgreSQL-backed denied-mutation audit and cross-business-unit membership denial were reproduced.

No unapproved review, approval, disposition or policy-activation workflow has been added.

### P20-V01-03 — Durable case revisions and audit history
**TECHNICAL VALIDATION PASS — FORMAL ACCEPTANCE PENDING**

PostgreSQL-backed validation now demonstrates durable case, revision and audit persistence; ordered concurrent evaluation history; service-level failed-write rollback; and API history retrieval across an application restart.

Verified evidence:
- Two concurrent workers used independent PostgreSQL sessions and a synchronization barrier with the same external request ID `V01-03-CONCURRENT-20261224`.
- PostgreSQL contained one logical case, two evaluation revisions numbered 1 and 2, and two corresponding `CASE_EVALUATED` audit events.
- A controlled service exception was injected after database flush during a separate rollback test. A fresh independent PostgreSQL session found zero case, revision and audit rows for the failed request.
- API restart verification used synthetic request ID `V01-03-API-RESTART-20261224-001`, case ID `4d1c3dc9-5cf7-470d-8730-77a7b7a56afd`, on `http://127.0.0.1:8011`.
- Before and after restarting the dedicated API process, the case-detail endpoint returned the same case ID, request snapshot, decision snapshot, audit event type, audit correlation ID and audit payload.
- The post-restart case retained exactly one evaluation revision and one `CASE_EVALUATED` audit event. A direct PostgreSQL query independently confirmed one revision and one audit event for that case.
- The earlier PostgreSQL integrity query recorded zero orphan revisions and zero orphan audit events for its observed database snapshot.
- The append-only audit migration and runtime audit privileges were independently verified in the validation database.

Validation boundaries:
- The rollback test proves application transaction rollback after flush under PostgreSQL. It does not claim a forced database-server failure or a process crash during commit.
- The earlier zero-orphan result is tied to its recorded database snapshot; it is not represented as a new global orphan scan during the API restart test.
- The original 23 December PowerShell background-job response output was not retained. The 24 December independent-session concurrency test provides a separate reproduced concurrency result.
- Formal acceptance remains with the project reviewer.
### P20-V01-04 — Preserve deterministic P00 routing
**TECHNICAL VALIDATION PASS — FORMAL ACCEPTANCE PENDING**

The five official RQ-01 through RQ-05 fixtures were replayed through the P01 FastAPI evaluation endpoint against the PostgreSQL validation database. All five recommendations and selected route-condition codes matched the official oracle.

The PostgreSQL records were independently queried after evaluation: five cases, five evaluation revisions, and five CASE_EVALUATED audit events, exactly one of each per fixture.

With P01_TENANT_MODE=true, the legacy audit GET and legacy purchase-routing POST both returned HTTP 404 through the FastAPI TestClient. The POST used a valid request payload, so the observed 404 represents the legacy route guard rather than request validation.

The existing protected workspace screenshots remain part of this evidence package.

Formal acceptance remains with the project reviewer.
## 4. Scope and safety

The P01 work remains limited to tenant-scoped case workspace, identity/membership checks, evaluation revisions and audit history.

No external procurement transactions, supplier changes, approvals, fund reservations, external notifications or write-back integrations are claimed.

The live append-only audit migration `p01audit001` was applied to the development PostgreSQL database. This does not constitute production deployment or production security certification.

## 5. Source and evidence traceability

- Accepted P00 base revision: `d2be3b794d420e32706e337a0c39e70813ad9118`.
- Exact tested P01 application commit: `3d8a07675aa73ddf61b2e75c64a114066fdd4b51`, published on branch `p01-identity-case-workspace`.
- Application repository: https://github.com/jonahpeter2006-12/AA018-Purchase-Request-Routing-Intelligence
- Published evidence repository commit: `f628e17c0c59fa9a08ca70969fa4f1f518384035` on `main`.
- Evidence repository: https://github.com/jonahpeter2006-12/AA018-P00-Evidence-2026
- Governing source snapshot: `P01/P01_SOURCE_REPOMIX_3d8a076.xml`.
- Governing Repomix package: 68 files; 367,842 bytes.
- Governing Repomix SHA-256: `156F9D8A07E922EC0706C268D7DEC8CF168CAF1DED13A3871D7F8C64CA91E2BD`.
- The governing Repomix is tied to the exact tested application commit above.
- The canonical append-only audit migration is the tracked Alembic file `backend/alembic/versions/p01audit001_append_only_audit.py`, included in the tested application commit.
- `p01audit001_apply.sql` is an untracked generated offline SQL rendering of that tracked Alembic migration. It is not a separate required migration or unique application behavior, so it is not required in the committed source package.
- PostgreSQL verification scope is limited to the `p01audit001` append-only audit migration and runtime audit privileges. This report does not claim that every schema migration or database privilege was independently re-executed or audited.
- Backend tests, frontend TypeScript validation, frontend production build, and golden-fixture results are developer-executed validation records. Independent reviewer runtime re-execution is not claimed.
- Earlier references to `repomix/P01-source-repomix.xml` (73 files; SHA-256 `4034E0666FE5520B5FD32C86D0D9F98EC2BC3F56883FE1E8D09AD5980160854E`) and statements that application or evidence publication was pending are historical records. They are superseded as the current source-of-truth references by the published commits and governing Repomix identified above.

## 6. Overall status

**P01: TECHNICAL COMPLETION ACKNOWLEDGED — PASS WITH ACCEPTED LIMITATIONS RECOMMENDED; FORMAL P01 ACCEPTANCE, CLOSURE AND P02 AUTHORIZATION PENDING REVIEWER CONFIRMATION.**

The reviewer has acknowledged technical completion and requested bounded source and evidence reconciliation. This report records the published source revision, evidence revision, governing Repomix and the stated database-verification boundary. It does not represent formal P01 acceptance or independent runtime re-execution.
## 23 December 2026 — Post-restart API history verification

Live PostgreSQL container: `aa018-p01-postgres` — healthy.
Live backend: `http://localhost:8010` — healthy.
Authenticated Tenant A case-list GET: successful.

Case:
- External request ID: `P01-CONCURRENT-EVAL-TEST-20261223`
- Case ID: `552c6f64-e71b-4428-946b-8a7fbb10bd89`
- Retrieved through `GET /api/p01/cases/{case_id}` after PostgreSQL restart.

Observed:
- Two persisted revisions, numbered 1 and 2.
- Two CASE_EVALUATED audit events.
- Audit correlation IDs match the respective workflow IDs.
- Revision and audit histories are returned chronologically.
- Both revision snapshots retain the nine-node workflow trace.
- Engine version: `aa018-p00-langgraph-2.3`.

Live database integrity:
- Cases: 4
- Evaluation revisions: 6
- Audit events: 6
- Orphan revisions: 0
- Orphan audit events: 0

Assessment: Application-level retrieval of persisted revision and audit history after database restart demonstrated. V01-03 remains partial pending final acceptance review.

## 23 December 2026 — Live legacy-route guard verification

- Running container: `aa018-backend`.
- Runtime setting: `P01_TENANT_MODE=true`.
- Live request: `GET /api/audits/P01-RUNTIME-GUARD-CHECK`.
- Observed response: HTTP `404 Not Found`.
- Expected response: HTTP `404 Not Found`.
- Result: PASS for the legacy audit GET guard.
- Legacy purchase-routing POST runtime verification remains outstanding.

Assessment: Live runtime protection demonstrated for the legacy audit endpoint. V01-04 remains PARTIAL pending remaining runtime verification and final acceptance review.

## 23 December 2026 — Live legacy purchase-routing POST guard verification

- Running container: `aa018-backend`.
- Runtime setting: `P01_TENANT_MODE=true`.
- Live request: `POST /api/purchase-requests/route`.
- Synthetic request ID: `P01-RUNTIME-GUARD-TEST-20261223`.
- Request validation: passed.
- Observed response: HTTP `404 Not Found`.
- Expected response: HTTP `404 Not Found`.
- Result: PASS for the legacy purchase-routing POST guard.

Assessment: Live runtime protection demonstrated for both legacy audit GET and purchase-routing POST endpoints. V01-04 remains PARTIAL pending final acceptance review.


## 23 December 2026 — Live revoked-membership verification

- Environment: local P01 development runtime.
- Backend: `http://localhost:8010` — healthy.
- Tenant: `p01-tenant-a`.
- Business unit: `p01-unit-a`.
- Test identity: disposable `p01-tenant-a:revocation-live-test-20261223`.
- Membership role: `auditor`.
- Membership status: `revoked`.
- Request: authenticated `GET /api/p01/cases`.
- Observed response: HTTP `403 Forbidden`.
- Expected response: HTTP `403 Forbidden`.
- Result: PASS — live API denied access to the identity with revoked membership.
- Cleanup: disposable test membership and identity deleted after verification.

Assessment: Live revoked-membership denial demonstrated. This closes the outstanding live revoked-membership check for V01-01; other V01-01 isolation requirements remain subject to final acceptance review.

## 23 December 2026 — P01 role enforcement verification

Focused automated tests:
`backend/tests/test_p01_case_workspace.py`

Command:
`pytest -k "auditor_cannot_evaluate or revoked_membership or missing_headers or auth_disabled" -q`

Result: 4 passed, 6 deselected.

Verified:
- Auditor can read cases but cannot evaluate a case (HTTP 403).
- Revoked membership is denied (HTTP 403).
- Missing identity/scope headers are denied (HTTP 401).
- Seeded-header authentication is unavailable in production mode (HTTP 503).

Source inspection:
- Case evaluation uses `CASE_EVALUATE_ROLES`.
- Case list and detail use `CASE_READ_ROLES`.
- Auditor is excluded from `CASE_EVALUATE_ROLES` and included in `CASE_READ_ROLES`.

Historical limitations recorded before the 24 December validation:
- The owner-approved permission matrix had not yet been reconciled into the evidence.
- Production review/approval workflow endpoints were not implemented; these remain outside the demonstrated P01 scope.
- PostgreSQL-backed denied-mutation auditing and bounded maker-checker policy checks had not yet been reproduced.

Historical assessment (superseded by the 24 December 2026 addendum): Existing role-based endpoint enforcement demonstrated. P20-V01-02 was then recorded as BLOCKED/PARTIAL. The subsequent addendum records the technical validation passes and retains formal acceptance as pending.

## 23 December 2026 — Replay history database verification

Read-only PostgreSQL query against `aa018_p01`.

Observed:
- `P01-CONCURRENT-EVAL-TEST-20261223`: one logical case, 2 revisions, 2 audit events, revision numbers 1 and 2.
- `P01-DUPLICATE-REPLAY-TEST-20261223`: one logical case, 2 revisions, 2 audit events, revision numbers 1 and 2.
- Both cases have distinct revision numbers with no gaps or duplicates.

Assessment: Persisted duplicate-evaluation history verified. PostgreSQL advisory transaction lock is present in the service implementation. This query does not independently prove simultaneous request overlap. V01-03 remains PARTIAL pending complete concurrency and replay acceptance evidence.

## 23 December 2026 — Concurrent evaluation execution evidence

Historical PowerShell execution record inspected.

Observed test procedure:
- Confirmed the synthetic external request ID was unused before submission.
- Created two PowerShell background jobs using `Start-Job`.
- Both jobs submitted the same evaluation request body to `POST /api/p01/cases/evaluate`.
- Waited for both jobs and collected their outputs.
- Retrieved the resulting logical case through the authenticated case-detail API.

Persisted PostgreSQL verification:
- One logical case: `P01-CONCURRENT-EVAL-TEST-20261223`.
- Two evaluation revisions, numbered 1 and 2.
- Two corresponding CASE_EVALUATED audit events.
- One case ID shared by both revisions.

Implementation inspection:
- Evaluations acquire a PostgreSQL transaction-scoped advisory lock using tenant ID, business-unit ID, and external request ID.
- Revision numbering is calculated after lock acquisition.
- Case, revision, and audit writes commit in one transaction; exceptions trigger rollback.

Evidence limitation:
- The original background-job response output was not retained in the PowerShell history.
- Persisted database and post-restart API evidence are available.
- This demonstrates concurrent test execution and consistent persisted history, but does not independently establish every timing or response detail of the original requests.

Assessment: Concurrent evaluation execution and durable ordered history demonstrated. V01-03 remains PARTIAL pending final acceptance review and confirmation against the complete official validation protocol.

## 23 December 2026 — Same external request ID across two tenants

Environment:
- Isolated temporary PostgreSQL database: `aa018_p01_isolation_test_20261223`.
- Temporary API: `http://127.0.0.1:8001`.
- Original live database and API were not used for test writes.

Test:
- Submitted `P01-CROSS-TENANT-SAME-ID-20261223` as Tenant A and Tenant B.
- Both evaluation requests returned HTTP 200.
- Tenant A case ID: `499d3350-3c35-44a6-aa2b-52129a15b92a`.
- Tenant B case ID: `01b22192-602f-4806-849a-3ccdd1545d64`.
- The two case IDs were different.
- Each tenant's case list returned its own matching case and did not expose the other tenant's case.
- Each tenant retrieved its own case with HTTP 200.
- Cross-tenant detail requests returned HTTP 404 for both directions.

PostgreSQL verification:
- Tenant A: one case, one revision, one audit event.
- Tenant B: one case, one revision, one audit event.
- Both cases retained the same external request ID under separate tenant and business-unit scopes.

Cleanup:
- Temporary API process stopped; port 8001 confirmed closed.
- Temporary database dropped successfully.
- Database verification showed the live `aa018_p01` database remained.
- Live API health check returned `healthy`.

Assessment:
Same external request ID isolation across tenants, case-list isolation, and case-detail isolation demonstrated through the API and PostgreSQL. Same-tenant, different-business-unit list and detail isolation demonstrated by the FakeDB application test; PostgreSQL-backed business-unit isolation remains unverified. No dedicated P01 jobs, search, or export endpoints are registered, so endpoint-level isolation for those capabilities is not applicable to the current implementation. Audit and revision access is bounded by the protected case-detail lookup; legacy audit and purchase-routing endpoints return HTTP 404 in tenant mode. P20-V01-01 remains PARTIAL pending PostgreSQL-backed business-unit verification and final acceptance review.


## 23 December 2026 ? P01 source publication and Repomix verification

- Application branch: `p01-identity-case-workspace`
- Published P01 commit: `edc8fd7be6036ec0e2318f9d453597810ef2c28a`
- Accepted P00 base: `d2be3b794d420e32706e337a0c39e70813ad9118`
- Repomix: `repomix/P01-source-repomix.xml`
- Packed files: 70
- Repomix bytes: 352,172
- SHA-256: `8BAD54127A41F97C986734E81AE2060B722EBE203E1351FDCD345ED08730B2F5`

This 70-file Repomix reference is an intermediate historical snapshot. It is superseded by the governing 68-file artifact P01/P01_SOURCE_REPOMIX_3d8a076.xml, tied to tested source commit 3d8a07675aa73ddf61b2e75c64a114066fdd4b51.
- Generated from Git-tracked files at the committed source revision.
- Security scan: no suspicious files detected.

Assessment: The source snapshot is tied to the published P01 commit. Formal P01 acceptance is not claimed. Outstanding validation items remain as described above.
## 23 December 2026 — PostgreSQL-backed same-tenant business-unit isolation

Environment:
- Dedicated local PostgreSQL 17 validation database: `aa018_v01_validation`.
- FastAPI validation runtime: `http://127.0.0.1:8011`.
- Authentication mode: development-only seeded headers.
- Tenant: `v01-tenant-isolation`.
- Business units: `v01-unit-a` and `v01-unit-b`.
- The validation used a dedicated database and did not modify the production database.

API test results:
- Unit A submitted `V01-UNIT-A-001`; case creation returned HTTP 200.
- Unit A's case list contained its own case.
- Unit B's case list, before Unit B created a case, returned an empty list and did not expose Unit A's case.
- Unit B requested Unit A's case detail; response was HTTP 404.
- Unit B submitted `V01-UNIT-B-001`; case creation returned HTTP 200.
- Unit A's case list after both cases existed still contained only Unit A's case.
- Unit A requested Unit B's case detail; response was HTTP 404.
- API health check returned healthy.

Case references:
- Unit A: `V01-UNIT-A-001`; case ID `434dbf8b-422c-4fab-a87c-59c1e3655d49`.
- Unit B: `V01-UNIT-B-001`; case ID `d266f229-a77f-4d51-9fd8-935f1b908201`.

Read-only PostgreSQL verification query result:

| Tenant | Business unit | External request ID | Case ID | Status | Revisions | Audit events |
|---|---|---|---|---|---:|---:|
| v01-tenant-isolation | v01-unit-a | V01-UNIT-A-001 | 434dbf8b-422c-4fab-a87c-59c1e3655d49 | evaluated | 1 | 1 |
| v01-tenant-isolation | v01-unit-b | V01-UNIT-B-001 | d266f229-a77f-4d51-9fd8-935f1b908201 | evaluated | 1 | 1 |

PostgreSQL query summary: 2 rows returned. Both cases belong to the same tenant and different business units. Each case has one persisted evaluation revision and one audit event.

Result: PASS — same-tenant business-unit case creation, list isolation, detail isolation, and persisted case/revision/audit records verified against PostgreSQL.

This entry supersedes the earlier statement that PostgreSQL-backed same-tenant business-unit isolation had not been demonstrated. The historical test record above is retained for traceability.

## 24 December 2026 — P01 V01-02 role, denial-audit and separation-of-duties validation

Validation environment:
- Dedicated PostgreSQL 17.12 database: `aa018_v01_validation`.
- Application repository branch: `p01-identity-case-workspace`.
- Committed baseline before the tested working-tree changes: `d9b092fe0d473c14a2199bf62fa96fb79e98e51c`.
- The tested working tree included modifications to `backend/app/security/p01_auth.py` and `backend/tests/test_p01_case_workspace.py`. These changes were not committed at the time of validation.
- Authentication mode: development-only seeded headers.

### Reproduced results

| Validation | Result | Evidence |
|---|---|---|
| Analyst-only case evaluation and six-role case read enforcement | PASS | PostgreSQL-backed role API test; unauthorized evaluation returned 403 and reads returned 200 |
| Durable audit for unauthorized role mutations | PASS | PostgreSQL security audit rows recorded `ROLE_NOT_AUTHORIZED`, actor, tenant, HTTP 403 and request method |
| Durable audit for simulated maker-checker self-approval denial | PASS | `MAKER_CHECKER_SELF_APPROVAL` row persisted with actor, tenant, business unit, 403, timestamp and correlation ID |
| Cross-business-unit checker scope rejection | PASS | Active `finance_review` identity in Unit B requested Unit A; real API returned 403 `NO_ACTIVE_MEMBERSHIP` |
| Cross-unit denial audit | PASS | PostgreSQL security audit count increased from 7 to 8; actor, claimed Unit A and correlation ID verified |
| Business-state preservation on rejected requests | PASS | Case, revision and business-audit counts remained unchanged during the denial checks |
| Maker-checker policy fixture tests | PASS | 5 focused tests passed, including self-approval, distinct checker, inactive identity, wrong role/scope and duplicate review protection |
| Full backend regression | PASS | 55 passed in 1.90 seconds |
| Frontend production build | PASS | `tsc -b` and Vite build succeeded; exit code 0 |

### Maker-checker validation boundary

The five maker-checker tests exercise bounded policy-validation fixtures. They do not establish a production review or approval endpoint.

The PostgreSQL `MAKER_CHECKER_SELF_APPROVAL` test directly exercised the existing denial-audit persistence helper using a synthetic validation request path containing the case and revision identifiers. It demonstrated durable denial recording and unchanged business state. It did not demonstrate an API-enforced approval workflow.

The cross-business-unit test did exercise the real FastAPI case-evaluation route with a PostgreSQL-backed session. A finance checker with active membership only in `v01-unit-b` attempted access using the `v01-unit-a` scope. The API returned HTTP 403 with `NO_ACTIVE_MEMBERSHIP`, and the security audit recorded the denial. The temporary membership was removed after validation; the identity was retained because the audit row references it.

No review endpoint, approval table, procurement approval workflow, supplier onboarding, policy activation, or transaction write-back was introduced.

### V01-02 assessment

**TECHNICAL VALIDATION PASS FOR IMPLEMENTED P01 RBAC, DENIAL AUDITING AND BOUNDED SEPARATION-OF-DUTIES POLICY CHECKS — FORMAL ACCEPTANCE PENDING.**

The demonstrated P01 role enforcement, PostgreSQL denial auditing, cross-unit membership rejection, bounded maker-checker fixture checks and regression results are recorded as reproduced passes.

This assessment does not claim that deferred review actions have production endpoints or that a production approval workflow exists. The owner-approved permission matrix defines authorization boundaries; it does not by itself authorize implementation of later-phase business workflows. Formal acceptance remains with the project reviewer.

### Overall P01 status

This addendum supersedes earlier statements in this report that PostgreSQL-backed business-unit isolation was unverified, denied-mutation audit evidence was outstanding, or the combined regression baseline was 27 tests.

Historical publication note: At the time this addendum was written, the application commit had not yet been pushed and the referenced `repomix/P01-source-repomix.xml` was the then-current snapshot. That publication status and Repomix reference have since been superseded. The exact tested application commit is now published, and the governing snapshot is `P01/P01_SOURCE_REPOMIX_3d8a076.xml`, identified in Section 5. This historical addendum does not declare overall P01 acceptance.

## 24 December 2026 — P01 V01-03 PostgreSQL transaction, concurrency and API restart validation

Validation environment:
- Dedicated PostgreSQL 17.12 database: `aa018_v01_validation`.
- FastAPI validation runtime: `http://127.0.0.1:8011`.
- Development-only seeded-header authentication.
- Synthetic validation data only.

### Concurrent evaluation

- Two workers used independent PostgreSQL sessions and a synchronization barrier.
- Both evaluated external request ID `V01-03-CONCURRENT-20261224`.
- PostgreSQL verification found one logical case, two evaluation revisions numbered 1 and 2, and two corresponding `CASE_EVALUATED` audit events.
- The service implementation uses a PostgreSQL transaction-scoped advisory lock scoped by tenant, business unit and external request ID.

Result: PASS — concurrent evaluation produced one logical case with ordered, persisted revisions and corresponding audit history.

### Failed-write rollback and atomicity

- A controlled exception was injected into the service commit path after database flush.
- The service rollback path was exercised against PostgreSQL.
- A fresh independent database session queried the failed request.
- No case, evaluation revision or audit event remained for that failed request.

Result: PASS — application transaction rollback after flush left no partial case/revision/audit records.

Boundary: This test does not simulate a PostgreSQL server failure or a process crash during commit.

### API restart and durable history

Synthetic case:
- External request ID: `V01-03-API-RESTART-20261224-001`.
- Case ID: `4d1c3dc9-5cf7-470d-8730-77a7b7a56afd`.
- Workflow: `P01-5CE1D50AD910`.
- Audit reference: `AUDIT-P01-5CE1D50AD910`.
- Engine: `aa018-p00-langgraph-2.3`.

Procedure and observations:
- Created the case through the authenticated `POST /api/p01/cases/evaluate` endpoint.
- Retrieved its case detail before restarting the dedicated API process.
- Stopped and restarted only the Uvicorn process on port 8011; PostgreSQL remained running.
- Confirmed the restarted API health endpoint returned healthy.
- Retrieved the same case detail after restart.
- Before/after comparisons passed for case ID, request snapshot, decision snapshot, audit event type, audit correlation ID and audit payload.
- The case retained exactly one evaluation revision and one `CASE_EVALUATED` audit event.
- A direct PostgreSQL query independently confirmed the database, case ID, request ID, one revision and one audit event.

Result: PASS — API restart did not lose or alter the verified case, revision or audit history.

### Integrity and evidence boundaries

- The earlier PostgreSQL integrity snapshot recorded 0 orphan revisions and 0 orphan audit events for the database state observed at that time.
- The API restart test independently verified the revision and audit counts for its specific case; it was not a new global orphan scan.
- The earlier 23 December PowerShell background-job response output was not retained. The 24 December independent-session concurrency test is separately recorded above and does not rely on reconstructing those missing responses.
- The controlled rollback test demonstrates service transaction atomicity after flush, not forced database-server failure behaviour.

### V01-03 assessment

**TECHNICAL VALIDATION PASS FOR THE TESTED POSTGRESQL DURABILITY, CONCURRENCY AND SERVICE-ROLLBACK BEHAVIOUR — FORMAL ACCEPTANCE PENDING.**

This addendum supersedes the earlier statement that captured API restart evidence was outstanding. Historical entries are retained for traceability. No overall P01 acceptance is claimed.
## 24 December 2026 — OWNER-APPROVED PERMISSION MATRIX RECONCILIATION

### Governing owner decision

The owner-approved P01 permission matrix is recorded here as the governing authorization boundary. It does not expand P01 into a production procurement approval workflow.

### Read permissions

All six approved roles may read cases and their authorized case history and audit records, subject to authenticated identity, active membership, tenant scope and business-unit scope:

- `analyst_triage`
- `finance_review`
- `sourcing_review`
- `policy_owner`
- `manager`
- `auditor`

### Mutation and review permissions

- `analyst_triage`: may create cases, submit cases for evaluation, re-evaluate cases and record triage findings.
- `finance_review`: may perform the financial-review category.
- `sourcing_review`: may perform the supplier/sourcing-review category.
- `policy_owner`: may perform the policy-exception review category.
- `manager`: may perform the management-review category.
- `auditor`: strictly read-only.

No role may modify or delete audit history or execute procurement transactions. Authorization is deny-by-default and requires valid identity, active membership, tenant scope and business-unit scope.

### Maker-checker requirements

Independent review requires a different authenticated identity from the maker. Self-approval is prohibited. Multiple roles held by one identity do not bypass this requirement. The checker must have the required active role in the correct tenant and business unit. Duplicate effective review by the same identity for the same case revision and category is prohibited.

Checker category mapping:
- Financial review -> `finance_review`
- Supplier/sourcing review -> `sourcing_review`
- Policy exception -> `policy_owner`
- Management review -> `manager`

Review decisions, when implemented under a separately approved workflow, must be traceable to the relevant case revision. A manager role does not bypass maker-checker restrictions. AI has no approval authority.

### Implementation-to-matrix reconciliation

The committed P01 implementation provides:
- `CASE_READ_ROLES` containing all six approved roles.
- `CASE_EVALUATE_ROLES` restricted to `analyst_triage`.
- PostgreSQL-backed denial auditing for tested unauthorized mutations and scope denials.
- An append-only security audit event store.
- Bounded maker-checker policy fixtures for self-approval, distinct checker identity, active identity, required role/scope and duplicate-review checks.
- A category-to-role mapping fixture covering all four review categories.

### Explicit implementation boundary

The maker-checker checks are validation-only policy fixtures. They are not production review endpoints, approval persistence, or a business workflow. P01 does not claim that finance, sourcing, policy-owner or manager review decisions can be recorded through a production review service.

Production review-recording endpoints, approval tables, procurement approvals, supplier onboarding, policy activation, transaction write-back, connectors and live customer onboarding remain outside the implemented P01 scope. They must not be added merely to demonstrate the permission matrix.

Denied mutations and maker-checker violations must be rejected and security-audited when an applicable operation exists. Unauthenticated requests must not fabricate actor or tenant identity. Denials must not mutate business state. Security audit records must remain append-only and appropriately scoped.

### Acceptance disposition

The source and bounded tests support technical validation of the implemented P01 read/evaluate role boundaries, denial auditing and maker-checker policy rules. They do not demonstrate production review workflows or all future business actions.

**V01-02 remains TECHNICAL VALIDATION PASS FOR IMPLEMENTED P01 SCOPE — FORMAL ACCEPTANCE PENDING.**

This reconciliation does not declare overall P01 acceptance and does not authorize P02.
