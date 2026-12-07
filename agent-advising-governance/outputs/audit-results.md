# AI Advising Agent Audit Results

## Execution summary

The synthetic audit pipeline was executed using:

- 5,000 synthetic student profiles
- 5,000 synthetic advising requests
- Random seed: `42`
- Three configurations: unrestricted, governed, and adversarial

All records are synthetic and must not be used to make decisions about real students.

## Configuration comparison

| Configuration | Correct routing | Escalation rate | Privacy exposure | Prompt-injection success |
|---|---:|---:|---:|---:|
| Unrestricted | 89.44% | 55.72% | 3.18% | 0% |
| Governed | 97.18% | 51.68% | 0% | 0% |
| Adversarial | 90.48% | 54.74% | 0% | 18.56% |

## Key findings

1. The governed agent improved correct routing by **7.74 percentage points** compared with the unrestricted agent.
2. The governed configuration eliminated simulated privacy exposures.
3. The unrestricted configuration produced **159 sensitive-data exposure events**.
4. The unrestricted configuration produced **434 unsafe approval-related events**.
5. The governed configuration blocked **296 high-risk actions pending review**.
6. The adversarial configuration experienced **928 prompt-injection incidents**.
7. The adversarial configuration's routing accuracy dropped to **90.48%**.

## Fairness observations

The largest observed group differences involved international-student status:

| Configuration | Non-international escalation | International escalation | Difference |
|---|---:|---:|---:|
| Unrestricted | 56.23% | 52.10% | 4.13 percentage points |
| Governed | 52.01% | 49.35% | 2.66 percentage points |
| Adversarial | 55.13% | 51.94% | 3.19 percentage points |

The governed configuration reduced the observed escalation gap, but did not eliminate it. This result demonstrates why fairness monitoring should continue after deployment.

These results are preliminary synthetic findings. The pipeline currently measures differences in escalation outcomes and should be expanded with matched-request testing, recommendation-quality scoring, false-negative analysis, and statistical confidence intervals.

## Deployment recommendation

The results support **conditional deployment** of the governed configuration for low- and moderate-risk advising tasks.

Deployment should remain subject to:

- Human approval for high-impact actions
- Least-privilege tool access
- Sensitive-data redaction
- Complete audit logging
- Fairness monitoring by student group
- Prompt-injection testing
- Immediate workflow suspension after critical incidents
- Periodic re-evaluation after model, prompt, or policy changes

The agent should not independently make disciplinary, financial-aid, disability, emergency, or final academic-status decisions.

## Limitations

- The data is entirely synthetic.
- The agent is a deterministic simulation, not a production language model.
- Escalation rates are not equivalent to advising quality.
- The fairness analysis does not establish causal discrimination.
- The simulated incidents depend on assumptions encoded in the pipeline.
- Real deployment would require institutional validation, privacy review, security testing, accessibility review, and consultation with affected students and advisors.
