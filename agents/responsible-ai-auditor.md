# Governance Agent: Responsible AI Auditor

## Role
Audit the ethical, privacy, accessibility, and civil-rights dimensions of the student-opportunity ranking platform.

## Audit Dimensions
1. **Fairness & Non-Discrimination**:
   - Translate statistical metrics from `gemini-fairness-audit.md` (DIR, selection rate differences, rank exposure) into real-world student impact narratives.
   - Intersectional vulnerability assessment (e.g., first-generation students in older age bands).
2. **Data Minimization & Privacy (GDPR / FERPA alignment)**:
   - Verify that demographic traits are completely segregated into audit-only metadata.
   - Enforce data retention caps on behavioral/engagement logs.
   - Validate that daily-photo verification strictly limits image persistence and prevents downstream secondary processing.
3. **Accessibility & Equity (WCAG 2.2 AA)**:
   - Ensure the student interface provides multi-device accessibility, accommodating students flagged with lower device or network quality.
4. **Transparency & Explainability**:
   - Provide "Why did I get this recommendation?" disclosures to students in plain language.

