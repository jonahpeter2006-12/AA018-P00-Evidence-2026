# P01 Evidence Index

Date: 24 December 2026

## Source revision

- Accepted P00 base revision: `d2be3b794d420e32706e337a0c39e70813ad9118`
- P01 branch: `p01-identity-case-workspace`
- P01 implementation commit: `3d8a07675aa73ddf61b2e75c64a114066fdd4b51`
- Application repository: https://github.com/jonahpeter2006-12/AA018-Purchase-Request-Routing-Intelligence
- Published branch: https://github.com/jonahpeter2006-12/AA018-Purchase-Request-Routing-Intelligence/tree/p01-identity-case-workspace
- The earlier P01 baseline was published. The V01-02 permission update is committed locally as `3d8a07675aa73ddf61b2e75c64a114066fdd4b51`; pushing this update is pending authorization. The accepted P00 base remains unchanged.
## Evidence files

1. `P01_VALIDATION_STATUS.md` — validation results and acceptance gaps.
2. `P01-source-repomix.xml` — source snapshot with working-tree diffs.
3. `P00_GOLDEN_ORACLE_COMPARISON.md` — exact official P00 routing oracle comparison (5/5 PASS).
4. `P01_EVIDENCE_INDEX.md` — this index.
5. `P01-01-tenant-a-case-workspace.png` — Tenant A analyst identity and persisted case workspace.
6. `P01-02-case-revision-audit-history.png` — persisted case detail showing two revisions and two audit events.

## Repomix verification

- File: `repomix/P01-source-repomix.xml`
- File size: 375,257 bytes
- Files packed: 73
- Generated from the committed application source revision identified below; that revision is locally committed and not yet pushed.
- Parsable XML mode: enabled.
- Security scan: no suspicious files detected.
- Source commit: `3d8a07675aa73ddf61b2e75c64a114066fdd4b51`

SHA-256: `4034E0666FE5520B5FD32C86D0D9F98EC2BC3F56883FE1E8D09AD5980160854E`

Checksum file: `repomix/P01-source-repomix.sha256`
## Reproduced validation

- P01 workspace tests: 10 passed.
- P00 workflow and graph tests: 17 passed.
- Combined backend tests: 27 passed.
- Frontend production build: PASS.
- Official P00 golden routing oracle: 5/5 exact inputs matched expected recommendations and routes.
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
- V01-03 remains PARTIAL: concurrent evaluation execution documented; PostgreSQL advisory locking inspected; one logical case with ordered revisions and matching audit events verified; post-restart API history retrieval, rollback, and zero-orphan checks demonstrated. Original job response output was not retained; final acceptance review remains pending.
- V01-04 remains PARTIAL: official P00 golden routing comparison passed 5/5; protected workspace screenshots captured; live legacy audit GET and purchase-routing POST both returned expected 404 responses with P01_TENANT_MODE=true; final acceptance review remains pending.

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

Tested source state: the V01-02 validation changes to `backend/app/security/p01_auth.py` and `backend/tests/test_p01_case_workspace.py` were subsequently committed as application commit `3d8a07675aa73ddf61b2e75c64a114066fdd4b51`. The refreshed Repomix at `repomix/P01-source-repomix.xml` represents that committed source revision. The application commit is locally committed; pushing it is pending authorization.
