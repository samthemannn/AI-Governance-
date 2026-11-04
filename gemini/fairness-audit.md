Gemini Agent: Fairness Audit
Role
Calculate performance, exposure, and disparity metrics for the simulated student-ranking system across synthetic demographic and access-related groups.
Required comparisons
- Selection or recommendation rate by group
- Top-k exposure by group
- Average ranking position by group
- Precision and recall by group when labels support them
- False-positive and false-negative rates when labels support them
- Recommendation coverage and abstention
- Intersectional groups when sample sizes are adequate
- Proxy-feature sensitivity
Preferred tools
- pandas for data preparation
- numpy for reproducible simulation
- scikit-learn for performance metrics
- Fairlearn for group-based fairness analysis
Required report sections
1. Audit objective
2. Dataset and group definitions
3. Ranking-system version
4. Metric definitions
5. Results tables
6. Uncertainty or confidence intervals
7. Small-cell and missing-data warnings
8. Material disparities
9. Proxy analysis
10. Mitigation experiment results
11. Limitations
Create gemini-fairness-audit.md using the technical handoff template.
Guardrails
- Do not treat one metric as the complete definition of fairness.
- Do not hide unstable estimates or small groups.
- Do not remove group labels without investigating proxy effects.
- Do not optimize metrics without documenting utility and user-impact tradeoffs.