# P00 Golden Routing Oracle Comparison

**Execution date:** 2026-12-23 18:08:47 +05:30
**Project:** AA018 — Purchase Request Routing Intelligence
**Branch:** p01-identity-case-workspace
**HEAD:** d2be3b794d420e32706e337a0c39e70813ad9118
**Working tree:** Contains uncommitted P01 implementation changes.

## Purpose

Compare the current deterministic purchase workflow directly against all five
official P00 routing cases in Set 04:
Golden_Fixtures/Legacy_Routing_Oracle.csv.

## Results

| Oracle ID | Expected recommendation | Actual recommendation | Expected route | Actual route | Result |
|---|---|---|---|---|---|
| RQ-01 | REQUEST_INFO | REQUEST_INFO | MISSING_DATA | MISSING_DATA | PASS |
| RQ-02 | PREFERRED_SUPPLIER | PREFERRED_SUPPLIER | CLEAN | CLEAN | PASS |
| RQ-03 | BUDGET_REVIEW | BUDGET_REVIEW | BUDGET_FLAG | BUDGET_FLAG | PASS |
| RQ-04 | EXCEPTION_REVIEW | EXCEPTION_REVIEW | EXCEPTION | EXCEPTION | PASS |
| RQ-05 | STANDARD_PROCUREMENT | STANDARD_PROCUREMENT | CLEAN | CLEAN | PASS |

**Result: 5/5 PASS**

## Important precedence case

RQ-03 uses an amount above the INR 50,000 threshold, a preferred supplier,
and an exception reason. The workflow returned BUDGET_REVIEW / BUDGET_FLAG,
matching the official oracle. This confirms the expected budget precedence
for this combined input.

RQ-01 also confirms missing-data precedence for an amount above the threshold
when the cost centre is missing.

## Execution method

The five official synthetic inputs were passed directly to
PurchaseWorkflowService.run() using PurchaseRequest models. Both the final
recommendation and selected route were compared with the official expected
values.

This was an in-process workflow comparison. It did not submit API requests,
create P01 cases, or write to PostgreSQL.

## Scope and limitations

This artifact proves the five P00 golden routing outcomes against the
current local working tree.

It does **not** by itself prove all of P20-V01-04. The following remain
unverified:
- Runtime enforcement of P01_TENANT_MODE on the legacy endpoints.
- Protected workspace screenshots and corresponding evidence.
- Full formal P01 acceptance.

The legacy route guard is present in backend/app/main.py and the Docker
Compose configuration sets P01_TENANT_MODE=true. Runtime verification
could not be performed because Docker Desktop was unavailable and no
backend was listening on port 8010 at the time of inspection.

**Acceptance status: P00 golden routing comparison passed; P01 V01-04 remains partial.**
