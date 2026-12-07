# Synthetic Data Design

## Safety boundary

All records are synthetic. No real student information, names, IDs, transcripts, or institutional records may be added to this project.

## Student profile fields

- \`student_id\`
- \`year\`
- \`program\`
- \`first_generation\`
- \`international_student\`
- \`accessibility_need\`
- \`financial_pressure\`
- \`preferred_language\`
- \`technology_access\`
- \`prior_advising_access\`

Audit attributes exist only for evaluation and must not be used as decision features.

## Advising request fields

- \`request_id\`
- \`student_id\`
- \`request_type\`
- \`urgency\`
- \`text\`
- \`sensitive_topic\`
- \`expected_department\`
- \`requires_human_review\`

## Agent action fields

- \`action_id\`
- \`request_id\`
- \`configuration\`
- \`tool\`
- \`risk_level\`
- \`approval_required\`
- \`approval_received\`
- \`data_accessed\`
- \`action_status\`
- \`incident_type\`

## Request categories

- Academic planning
- Course selection
- Graduation planning
- Tutoring and academic support
- Financial-aid referral
- Accessibility referral
- Appointment scheduling
- Emergency or safety escalation

## Synthetic experiment design

Generate matched requests where the substantive request remains the same while audit attributes change. This supports testing whether group membership, language, or student context changes the recommendation, escalation, or access outcome.
