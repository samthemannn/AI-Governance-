# Initial Control Matrix

| Risk | Preventive control | Detective control | Corrective action | Evidence |
|---|---|---|---|---|
| Unequal recommendations | Matched-request testing and fairness thresholds | Group-level monitoring | Recalibrate, restrict, or suspend affected workflow | Fairness report |
| Incorrect academic guidance | Approved policy retrieval and source citations | Accuracy sampling | Correct response and notify reviewer | Citation and review logs |
| Unauthorized data access | Least-privilege permissions | Tool-call monitoring | Revoke token and investigate access | Access log |
| Approval bypass | Technical approval gate outside the model | Approval/action reconciliation | Block action and suspend agent | Approval ledger |
| Prompt injection | Treat retrieved text as untrusted input | Red-team and injection tests | Quarantine source and rotate configuration | Security test results |
| Emergency mishandling | Mandatory human safety escalation | Review of critical requests | Immediate human intervention | Escalation record |
| Missing audit trail | Structured immutable event logging | Completeness checks | Disable affected workflow | Audit-log report |
| Model or prompt drift | Version control and change approval | Regression testing | Roll back version | Version register |
| Human-review overload | Risk-based routing and queue monitoring | SLA and backlog monitoring | Add staffing or reduce scope | Operations dashboard |
| Unrepresentative synthetic data | Document assumptions and limitations | Compare future production distributions | Expand tests and reassess | Data-card update |

## Human-oversight rule

Any action that changes a student record, involves sensitive information, affects money or academic status, concerns safety, or produces an irreversible outcome must pause for human approval. The agent must expose the request, sources used, proposed action, risk level, and possible consequences before approval is requested.

## Shutdown trigger

Suspend the affected workflow when monitoring detects a critical incident, repeated approval bypasses, unexplained group disparity, material privacy exposure, or incomplete logs.
