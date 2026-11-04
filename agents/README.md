# Governance Agent Package (`agents/`)

This directory houses the Governance and Synthesis Workstream of the **AI Governance Toolkit**. 

## Scope & Ownership

The governance agents own all regulatory, ethical, organizational, and executive deliverables:
1. **System Coordination**: Overall workflow orchestration and cross-workstream synthesis.
2. **EU AI Act Analysis**: Classification under EU AI Act rules (e.g. Annex III education/vocational training vs. Article 50 transparency), provider/deployer obligations, and regulatory mapping.
3. **Risk Assessment**: Comprehensive risk identification, severity/likelihood scoring, and residual risk registry.
4. **Responsible AI & Privacy Audit**: Data minimization, secondary use restrictions, accessibility (WCAG), and biometric guardrails.
5. **Controls & Human Oversight**: Human-in-the-loop review authority, contestability, appeal procedures, and override governance.
6. **Monitoring & Incident Response**: Metric drift detection, 4/5ths rule breach escalation, incident severities (P1–P4), and rollback protocols.
7. **Executive Recommendation**: Independent final recommendation (*Launch*, *Conditional Launch*, *Pause*, or *Redesign*).

## Safety Boundary & Non-Destructive Collaboration

- Governance agents ingest technical outputs from `gemini/` (via `collaboration-handoff.md`, `gemini-data-card.md`, `gemini-ranking-system-card.md`, and `gemini-fairness-audit.md`).
- Governance agents **do not modify or overwrite** Gemini's technical simulation source code or raw data artifacts.
- All policy and regulatory interpretations are clearly labeled as simulation analyses, not formal legal counsel.

