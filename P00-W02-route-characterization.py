from backend.app.models.purchase_request import PurchaseRequest
from backend.app.services.purchase_workflow_service import PurchaseWorkflowService

cases = [
    {
        "id": "W02-06",
        "description": "Missing category + budget unavailable",
        "overrides": {"category": None, "budget_available": False},
        "recommendation": "REQUEST_INFO",
        "route": "MISSING_DATA",
        "node": "request_info_route",
    },
    {
        "id": "W02-07",
        "description": "Amount above threshold + exception reason",
        "overrides": {"amount": "60000.00", "exception_reason": "Urgent exception"},
        "recommendation": "BUDGET_REVIEW",
        "route": "BUDGET_FLAG",
        "node": "budget_review_route",
    },
    {
        "id": "W02-08",
        "description": "Preferred supplier + exception reason",
        "overrides": {"preferred_supplier": True, "exception_reason": "Non-standard terms"},
        "recommendation": "EXCEPTION_REVIEW",
        "route": "EXCEPTION",
        "node": "exception_review_route",
    },
    {
        "id": "W02-09",
        "description": "Preferred supplier + no exception",
        "overrides": {"preferred_supplier": True},
        "recommendation": "PREFERRED_SUPPLIER",
        "route": "CLEAN",
        "node": "clean_procurement_route",
    },
    {
        "id": "W02-10",
        "description": "Standard valid request",
        "overrides": {},
        "recommendation": "STANDARD_PROCUREMENT",
        "route": "CLEAN",
        "node": "clean_procurement_route",
    },
    {
        "id": "W02-11",
        "description": "High urgency without configured exception",
        "overrides": {"urgency": "HIGH"},
        "recommendation": "STANDARD_PROCUREMENT",
        "route": "CLEAN",
        "node": "clean_procurement_route",
    },
]

base = {
    "request_id": "PR-P00-W02",
    "requester_name": "P00 Baseline Validation",
    "category": "OFFICE_SUPPLIES",
    "amount": "1500.00",
    "cost_center": "CC-101",
    "budget_available": True,
    "preferred_supplier": False,
    "urgency": "NORMAL",
    "exception_reason": None,
}

passed = 0

print("P00 W02 — ROUTE CHARACTERIZATION")
print("Source: pinned clean export")
print("-" * 72)

for case in cases:
    data = {**base, **case["overrides"]}
    request = PurchaseRequest(**data)
    service = PurchaseWorkflowService()
    result = service.run(request)

    actual_recommendation = result.final_recommendation["recommendation"]
    actual_route = result.selected_route
    trace_nodes = [event["node"] for event in result.node_trace]

    checks = {
        "recommendation": actual_recommendation == case["recommendation"],
        "selected route": actual_route == case["route"],
        "route node": len(trace_nodes) >= 3 and trace_nodes[-3] == case["node"],
        "summary node": len(trace_nodes) >= 2 and trace_nodes[-2] == "summarize_justification",
        "audit node": len(trace_nodes) >= 1 and trace_nodes[-1] == "explanation_audit",
    }

    ok = all(checks.values())
    passed += int(ok)

    print(f"\n{case['id']}: {case['description']}")
    print(f"Expected: {case['recommendation']} / {case['route']}")
    print(f"Actual:   {actual_recommendation} / {actual_route}")
    print(f"Route node: {trace_nodes[-3] if len(trace_nodes) >= 3 else 'MISSING'}")
    print("Checks:", ", ".join(f"{k}={'PASS' if v else 'FAIL'}" for k, v in checks.items()))
    print("RESULT:", "PASS" if ok else "FAIL")

print("\n" + "-" * 72)
print(f"TOTAL: {passed}/{len(cases)} passed")

if passed != len(cases):
    raise SystemExit(1)

print("W02 ADDITIONAL SCENARIOS: PASS")
