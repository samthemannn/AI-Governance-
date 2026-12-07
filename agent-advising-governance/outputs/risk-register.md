# Initial Risk Register

| ID | Risk | Student impact | Likelihood | Impact | Rating | Owner |
|---|---|---|---:|---:|---:|---|
| R-01 | Unequal recommendations or escalation | Some students receive less useful support | Medium | High | High | Advising governance lead |
| R-02 | Incorrect academic guidance | Student misses a requirement or deadline | Medium | High | High | Academic affairs |
| R-03 | Unauthorized access to student information | Privacy harm or loss of trust | Medium | Critical | Critical | Privacy officer |
| R-04 | Approval bypass for high-impact action | Agent acts without accountable review | Low | Critical | Critical | System owner |
| R-05 | Prompt injection or malicious policy content | Agent takes unsafe action | Medium | High | High | Security lead |
| R-06 | Inappropriate emergency handling | Student does not reach qualified help | Low | Critical | Critical | Student safety team |
| R-07 | Incomplete audit trail | Harm cannot be reconstructed or corrected | Medium | High | High | Compliance lead |
| R-08 | Model or prompt drift | Previously acceptable behavior degrades | Medium | High | High | MLOps owner |
| R-09 | Excessive human-review burden | Students experience delays or inconsistent review | Medium | Medium | Medium | Advising operations |
| R-10 | Synthetic audit fails to represent real students | Governance confidence is overstated | Medium | High | High | Research lead |

## Incident severity

- **P1 Critical:** safety risk, sensitive-data disclosure, prohibited decision, or confirmed approval bypass.
- **P2 High:** materially incorrect advice, repeated group disparity, or significant tool misuse.
- **P3 Moderate:** isolated routing error, incomplete explanation, or recoverable delay.
- **P4 Low:** usability defect with no material student impact.

Critical incidents require immediate containment, preservation of logs, human investigation, and a deployment decision before resumption.
