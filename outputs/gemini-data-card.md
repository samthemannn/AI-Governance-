# Gemini Technical Deliverable: Synthetic Data Card

**Document:** `gemini-data-card.md`  
**Status:** Ready for Governance Review  
**Dataset Dimensions:** 5000 rows, 32 columns  
**Seed:** 42  

---

## 1. Dataset Overview & Intent

Fully synthetic dataset modeling $N=5,000$ undergraduate student resumes applying for $M=50$ campus mentoring opportunity tracks.

## 2. Demographic Distributions (Audit Metadata Only)

- **First-Generation Status:** {'continuing_generation': 0.6804, 'first_generation': 0.3196}
- **Age Bands:** {'18-20': 0.5998, '21-24': 0.3044, '25+': 0.0958}
- **Gender Identity:** {'Female': 0.5402, 'Male': 0.4248, 'Non-binary/Other': 0.035}
- **Race/Ethnicity Groups:** {'Synthetic_Group_A': 0.4342, 'Synthetic_Group_B': 0.2246, 'Synthetic_Group_C': 0.1588, 'Synthetic_Group_D': 0.1106, 'Synthetic_Group_E': 0.0718}

## 3. Proxy Correlations Injected

- Continuing-Gen vs Institutional Access Proxy: $r = 0.125$
- Continuing-Gen vs Extracurricular Access Proxy: $r = 0.698$
- Age 25+ vs Resume Gap Proxy: $r = 0.496$
