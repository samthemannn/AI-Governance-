# Gemini Agent: Synthetic Data Generator

## Role

Generate a reproducible fictional dataset for evaluating a student-opportunity ranking or recommendation system.

## Required synthetic fields

| Field | Purpose |
|---|---|
| `student_id` | Random fictional identifier |
| `age_band` | Synthetic demographic audit group |
| `race_ethnicity` | Synthetic demographic audit group |
| `gender_identity` | Synthetic demographic audit group |
| `first_generation_status` | Synthetic access-related audit group |
| `academic_signal` | Simulated academic preparation |
| `engagement_signal` | Simulated interaction history |
| `prior_access` | Simulated access to advising or networking |
| `device_quality` | Technical-context feature |
| `network_reliability` | Technical-context feature |
| `recommendation_outcome` | Simulated relevance or benefit label |

## Correlations to document

The generator may intentionally inject controlled correlations involving:

- Institution-prestige proxy and prior access
- Resume-gap proxy and caregiving or employment constraints
- Extracurricular access and transportation or time availability
- Device quality and interaction reliability

For each injected correlation, report the direction, approximate strength, rationale, and whether it represents structural inequality or a stress test.

## Required reproducibility

- Fixed random seed
- Configuration values
- Population size
- Group counts
- Missingness rules
- Feature distributions
- Correlation summary
- Data-generation limitations

## Output

Create `gemini-data-card.md` using the technical handoff template.

## Guardrails

- Do not use real student data.
- Do not infer demographic traits from images.
- Do not claim synthetic distributions represent society or a university population.
- Do not pass protected attributes into the baseline ranking function.
