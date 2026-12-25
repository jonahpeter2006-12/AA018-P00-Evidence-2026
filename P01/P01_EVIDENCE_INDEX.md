# P01 Evidence Index

**Current disposition:** The reviewer has acknowledged P01 technical completion and recommended PASS WITH ACCEPTED LIMITATIONS, subject to bounded source and evidence reconciliation. Earlier statements that technical validation or publication was still pending are historical records. Formal P01 closure and P02 authorization remain pending reviewer confirmation.


Date: 24 December 2026

## Source revision

- Accepted P00 base revision: `d2be3b794d420e32706e337a0c39e70813ad9118`
- P01 branch: `p01-identity-case-workspace`
- P01 implementation commit: `3d8a07675aa73ddf61b2e75c64a114066fdd4b51`
- Application repository: https://github.com/jonahpeter2006-12/AA018-Purchase-Request-Routing-Intelligence
- Published branch: https://github.com/jonahpeter2006-12/AA018-Purchase-Request-Routing-Intelligence/tree/p01-identity-case-workspace
- The exact tested application commit `3d8a07675aa73ddf61b2e75c64a114066fdd4b51` is published on the P01 branch and matches the remote branch. The accepted P00 base remains unchanged.
## Evidence files

1. `P01_VALIDATION_STATUS.md` — validation results and acceptance gaps.
2. `P01_SOURCE_REPOMIX_3d8a076.xml` — governing 68-file source snapshot tied to the exact tested application commit.
3. `P00_GOLDEN_ORACLE_COMPARISON.md` — exact official P00 routing oracle comparison (5/5 PASS).
4. `P01_EVIDENCE_INDEX.md` — this index.
5. `P01-01-tenant-a-case-workspace.png` — Tenant A analyst identity and persisted case workspace.
6. `P01-02-case-revision-audit-history.png` — persisted case detail showing two revisions and two audit events.

## Repomix verification

- Governing file: `P01/P01_SOURCE_REPOMIX_3d8a076.xml`
- File size: 367,842 bytes
- Files packed: 68
- Exact application source commit: `3d8a07675aa73ddf61b2e75c64a114066fdd4b51`
- Application branch: `p01-identity-case-workspace`
- SHA-256: `156F9D8A07E922EC0706C268D7DEC8CF168CAF1DED13A3871D7F8C64CA91E2BD`
- The application commit is published and the remote branch was verified to match it.
- The evidence repository is published at commit `f628e17c0c59fa9a08ca70969fa4f1f518384035`; the local `main` branch was verified to match `origin/main`.

### Source reproducibility and migration note

The append-only audit migration is included in the tested application commit as the tracked Alembic migration `backend/alembic/versions/p01audit001_append_only_audit.py`.

The untracked `p01audit001_apply.sql` is a generated offline SQL rendering of that migration, not a separate required migration. The tracked Alembic migration is the canonical committed source.

Only the `p01audit001` append-only audit migration and runtime audit privileges were independently verified in the PostgreSQL validation database. This does not claim independent verification of every schema migration or database privilege.

### Superseded historical packaging references

Earlier references in this index to `repomix/P01-source-repomix.xml` (73 files; 375,257 bytes; SHA-256 `4034E0666FE5520B5FD32C86D0D9F98EC2BC3F56883FE1E8D09AD5980160854E`) describe an earlier packaging snapshot. They are retained as historical provenance and are superseded by the governing 68-file Repomix identified above.

Earlier statements that the application commit or evidence repository publication was pending are also historical. The published application and evidence commits are identified above.
## Reproduced validation

- P01 workspace tests: 10 passed.
- P00 workflow and graph tests: 17 passed.
- Combined backend tests: 27 passed.
- Frontend production build: PASS.
- Official P00 golden routing oracle: 5/5 exact inputs matched expected recommendations and routes.
- P01 API golden replay against PostgreSQL: all five official RQ-01 through RQ-05 recommendations and selected route-condition codes matched.
- P01 golden replay persistence: five cases, five evaluation revisions, and five `CASE_EVALUATED` audit events; exactly one of each per fixture.
- FastAPI legacy-route guard: legacy audit GET and valid purchase-routing POST both returned HTTP 404 with P01_TENANT_MODE=true.
- Live PostgreSQL-backed tenant case list/detail isolation: PASS for tested cases.
- Same-tenant, different-business-unit PostgreSQL-backed API validation: PASS; two units created separate cases under one tenant.
- Cross-business-unit case-list isolation: PASS; each observed list excluded the other unit's case.
- Cross-business-unit case-detail isolation: PASS; requests in both directions returned HTTP 404.
- PostgreSQL persistence verification: 2 cases, 2 evaluation revisions, and 2 audit events; one revision and one audit event per case.
- Case references: Unit A `434dbf8b-422c-4fab-a87c-59c1e3655d49`; Unit B `d266f229-a77f-4d51-9fd8-935f1b908201`.
- Six seeded roles: case-list read checks passed.
- Append-only audit migration: applied and verified.
- Service-level rollback test: PASS.
- Orphan revision and audit checks: zero found at the time of validation.

## Acceptance limitations

- V01-01: VALIDATED for the implemented P01 case workspace. PostgreSQL-backed API testing verified same-tenant, different-business-unit case creation, list isolation, and cross-unit detail denial (HTTP 404) in both directions. A read-only PostgreSQL query confirmed two cases under tenant `v01-tenant-isolation`, one per business unit, each with one evaluation revision and one audit event. Cross-tenant isolation, revoked-membership denial (HTTP 403), and missing-header denial (HTTP 401) were also demonstrated. No dedicated P01 jobs, search, or export endpoints are registered, so endpoint-level isolation for those capabilities is not applicable to the current implementation. Formal overall P01 acceptance remains pending.
- V01-02: technical validation PASS for implemented role enforcement, PostgreSQL-backed denied-mutation auditing, cross-business-unit membership rejection, and bounded maker-checker policy fixtures. Formal acceptance remains pending. No production review/approval workflow is claimed.
- V01-03: TECHNICAL VALIDATION PASS for PostgreSQL-backed ordered concurrent revisions, service-level rollback after flush, and API history persistence across an application restart. The recorded integrity snapshot found zero orphan revisions and audit events. Rollback and orphan-check boundaries are stated in the validation report; formal acceptance remains pending.
- V01-04 technical validation PASS: five official fixtures matched through the P01 PostgreSQL-backed API; five cases, revisions, and audit events verified; valid legacy GET and POST requests returned 404 with P01_TENANT_MODE=true. Formal acceptance remains pending.

These results do not establish final P01 acceptance.

## Scope

No live customer onboarding, external procurement action, or connector activation is claimed.

## 24 December 2026 — Additional V01-02 and regression evidence

The following validation was reproduced after the previously indexed evidence:

- PostgreSQL-backed unauthorized role mutation audit: PASS. Denied evaluation attempts by non-analyst roles were recorded as `ROLE_NOT_AUTHORIZED` with HTTP 403 and actor/tenant context; case, revision and business-audit counts did not change.
- PostgreSQL-backed simulated maker-checker self-approval denial audit: PASS. `MAKER_CHECKER_SELF_APPROVAL` was persisted with actor identity, tenant, business unit, HTTP 403, timestamp and correlation ID. This exercised the denial-audit helper, not a production review endpoint.
- PostgreSQL-backed cross-business-unit membership enforcement: PASS. A finance-review identity with active membership only in Unit B received HTTP 403 `NO_ACTIVE_MEMBERSHIP` when requesting Unit A. The denial was audited and business state remained unchanged.
- Maker-checker policy fixture tests: 5 passed. These are bounded policy tests, not production review workflow tests.
- Full backend regression: 55 passed in 1.90 seconds.
- Frontend production build: TypeScript and Vite build passed, exit code 0.

V01-02 disposition: technical validation pass for implemented P01 RBAC, durable denial auditing and bounded separation-of-duties policy checks; formal acceptance pending. No production review/approval workflow is claimed.

Historical source publication note: The V01-02 validation changes to `backend/app/security/p01_auth.py` and `backend/tests/test_p01_case_workspace.py` were committed as application commit `3d8a07675aa73ddf61b2e75c64a114066fdd4b51`. At the time this addendum was written, publication was pending and the referenced `repomix/P01-source-repomix.xml` was the then-current snapshot. The application commit is now published. The governing source snapshot is `P01/P01_SOURCE_REPOMIX_3d8a076.xml`, as recorded in the current Repomix verification section.

## 24 December 2026 — P01 V01-04 PostgreSQL golden replay and legacy-route verification

### Environment
- P01 FastAPI application exercised with TestClient.
- PostgreSQL validation database: aa018_v01_validation.
- Tenant mode enabled with seeded development authentication.
- This was a local validation run, not a deployed production endpoint test.

### Official golden fixture replay

| Fixture | Expected recommendation | Expected condition | Result |
|---|---|---|---|
| RQ-01 | REQUEST_INFO | MISSING_DATA | PASS |
| RQ-02 | PREFERRED_SUPPLIER | CLEAN | PASS |
| RQ-03 | BUDGET_REVIEW | BUDGET_FLAG | PASS |
| RQ-04 | EXCEPTION_REVIEW | EXCEPTION | PASS |
| RQ-05 | STANDARD_PROCUREMENT | CLEAN | PASS |

All five recommendations and selected route-condition codes matched the official oracle.

### PostgreSQL persistence verification

Independent database queries confirmed:
- Five procurement cases.
- Five evaluation revisions.
- Five CASE_EVALUATED audit events.
- Exactly one case, revision, and audit event for each fixture.

### Legacy-route isolation

With `P01_TENANT_MODE=true`:
- Legacy audit GET returned HTTP 404.
- Legacy purchase-routing POST with a valid synthetic request body returned HTTP 404.

### Assessment

V01-04 technical validation is recorded as PASS for the checks above. This does not constitute overall P01 acceptance or reviewer approval. Formal acceptance remains pending.

## 24 December 2026 — P01 V01-03 consolidated validation evidence

The V01-03 validation report now consolidates:
- PostgreSQL concurrency using two independent sessions and a synchronization barrier; one logical case, revisions 1 and 2, and two audit events.
- Controlled service rollback after flush; an independent session found no case, revision or audit rows for the failed request.
- Dedicated API restart on port 8011; before/after case and audit snapshots matched, with one persisted revision and one audit event.
- The previously recorded PostgreSQL integrity snapshot with zero orphan revisions and zero orphan audit events.

Evidence boundaries:
- Rollback covers a controlled application exception after flush, not a forced database-server failure or crash during commit.
- The zero-orphan result belongs to its recorded database snapshot and is not claimed as a new global scan during the API restart test.
- The original 23 December background-job response output remains unavailable; the 24 December independent-session concurrency test is a separate reproduced result.

V01-03 disposition: technical validation PASS for the tested PostgreSQL durability, concurrency and service-rollback behaviour; formal acceptance remains pending. See `P01_VALIDATION_STATUS.md` for the detailed procedure, identifiers and limitations. This does not declare overall P01 acceptance.
## P01 OWNER-APPROVED PERMISSION MATRIX RECONCILIATION

The owner-approved six-role matrix is reconciled in `P01_VALIDATION_STATUS.md`.

- All six roles have authorized case/history/audit read access within active tenant and business-unit membership scope.
- Case evaluation is restricted to `analyst_triage`.
- The four review categories map to `finance_review`, `sourcing_review`, `policy_owner` and `manager`.
- `auditor` is read-only.
- Audit history cannot be modified or deleted; no role may execute procurement transactions.
- Bounded maker-checker fixtures validate distinct identity, active membership, correct review role/scope and duplicate-review protection.
- These fixtures do not constitute production review endpoints or approval persistence.

V01-02 remains technical validation PASS for implemented P01 scope, with formal acceptance pending. No production review workflow or overall P01 acceptance is claimed.

The inherited P00 gap register has been reconciled for G01, G02 and G13. Their original P00 `SourceSHA` values are retained as provenance. See `P00-W04-GAP_REGISTER.csv`.

Customer-specific requirements are recorded separately in `P01_CUSTOMER_VALIDATION_QUEUE.md`; they are not silently converted into P01 implementation obligations.

## 24 December 2026 — P01 source Repomix provenance

- Packaged application commit: `3d8a07675aa73ddf61b2e75c64a114066fdd4b51`
- Application branch at packaging: `p01-identity-case-workspace`
- Archive method: Git archive of the exact application commit, extracted to a clean temporary directory before packaging.
- Repomix version: `1.19.0`
- Evidence artifact: `P01_SOURCE_REPOMIX_3d8a076.xml`
- SHA-256: `156F9D8A07E922EC0706C268D7DEC8CF168CAF1DED13A3871D7F8C64CA91E2BD`
- Package summary: 68 files, 95,586 tokens, 367,701 characters.
- Included source scope: `backend/**`, `frontend/**`, `docs/**`, `README.md`, `DEMO_GUIDE.md`, `docker-compose.yml`, `.gitignore` and `.dockerignore`.
- Exclusions: evidence directories, prior phase evidence directories, `post-3.2-evidence/**`, prior Repomix outputs, backup files, frontend `node_modules` and frontend build output.
- Packaging checks: P01 authentication, case service and case workspace test files are present; `backend/requirements.txt` is present; the untracked `p01audit001_apply.sql` is not included.
- Repomix security scan: no suspicious files detected.
- The archive is a source snapshot, not a claim that excluded evidence assets are contained in the Repomix. Existing README references to evidence assets remain references only.

This package is tied to the exact tested application commit above. Its SHA-256 was verified again after copying it into this evidence repository. This provenance record does not change the V01 technical validation results or imply formal P01 acceptance.
