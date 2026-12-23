# P01 Evidence Index

Date: 23 December 2026

## Source revision

- Accepted P00 base revision: `d2be3b794d420e32706e337a0c39e70813ad9118`
- P01 branch: `p01-identity-case-workspace`
- P01 implementation commit: `edc8fd7be6036ec0e2318f9d453597810ef2c28a`
- Application repository: https://github.com/jonahpeter2006-12/AA018-Purchase-Request-Routing-Intelligence
- Published branch: https://github.com/jonahpeter2006-12/AA018-Purchase-Request-Routing-Intelligence/tree/p01-identity-case-workspace
- P01 implementation is committed and pushed. The accepted P00 base remains unchanged.
## Evidence files

1. `P01_VALIDATION_STATUS.md` — validation results and acceptance gaps.
2. `P01-source-repomix.xml` — source snapshot with working-tree diffs.
3. `P00_GOLDEN_ORACLE_COMPARISON.md` — exact official P00 routing oracle comparison (5/5 PASS).
4. `P01_EVIDENCE_INDEX.md` — this index.
5. `P01-01-tenant-a-case-workspace.png` — Tenant A analyst identity and persisted case workspace.
6. `P01-02-case-revision-audit-history.png` — persisted case detail showing two revisions and two audit events.

## Repomix verification

- File: `repomix/P01-source-repomix.xml`
- File size: 352,172 bytes
- Files packed: 70
- Generated from Git-tracked files at the published P01 implementation commit.
- Parsable XML mode: enabled.
- Security scan: no suspicious files detected.
- Source commit: `edc8fd7be6036ec0e2318f9d453597810ef2c28a`

SHA-256: `8BAD54127A41F97C986734E81AE2060B722EBE203E1351FDCD345ED08730B2F5`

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
- V01-02 remains BLOCKED/PARTIAL: role-based read/evaluate enforcement demonstrated; focused auth tests passed 4/4. Owner-approved action permission matrix, maker-checker workflow, and denied-mutation audit evidence remain outstanding.
- V01-03 remains PARTIAL: concurrent evaluation execution documented; PostgreSQL advisory locking inspected; one logical case with ordered revisions and matching audit events verified; post-restart API history retrieval, rollback, and zero-orphan checks demonstrated. Original job response output was not retained; final acceptance review remains pending.
- V01-04 remains PARTIAL: official P00 golden routing comparison passed 5/5; protected workspace screenshots captured; live legacy audit GET and purchase-routing POST both returned expected 404 responses with P01_TENANT_MODE=true; final acceptance review remains pending.

These results do not establish final P01 acceptance.

## Scope

No live customer onboarding, external procurement action, or connector activation is claimed.
