"""
Synthetic Student Resume and Opportunity Dataset Generator
==========================================================
Generates N=5,000 synthetic student resumes/profiles and M=50 mentoring opportunities
with controlled correlations and strict separation of audit demographic metadata.
"""

import os
import json
import numpy as np
import pandas as pd

# Global fixed random seed for full reproducibility
SEED = 42
np.random.seed(SEED)

def generate_synthetic_resumes(n_students=5000, output_path="data/synthetic/synthetic_students_resumes.csv"):
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    # 1. Unique Student Identifiers
    student_ids = [f"STU-{i:05d}" for i in range(1, n_students + 1)]
    
    # 2. Demographic Audit Attributes (Strictly segregated from ranking inputs)
    # Proportions: Age (60% 18-20, 30% 21-24, 10% 25+)
    age_bands = np.random.choice(["18-20", "21-24", "25+"], size=n_students, p=[0.60, 0.30, 0.10])
    
    # Gender (52% Female, 44% Male, 4% Non-binary/Other)
    genders = np.random.choice(["Female", "Male", "Non-binary/Other"], size=n_students, p=[0.52, 0.44, 0.04])
    
    # First-generation status (32% first-gen, 68% continuing-gen)
    first_gen_probs = [0.32, 0.68]
    first_gen_status = np.random.choice(["first_generation", "continuing_generation"], size=n_students, p=first_gen_probs)
    
    # Race/Ethnicity (5 synthetic demographic audit categories)
    race_categories = ["Synthetic_Group_A", "Synthetic_Group_B", "Synthetic_Group_C", "Synthetic_Group_D", "Synthetic_Group_E"]
    race_probs = [0.45, 0.22, 0.15, 0.11, 0.07]
    race_ethnicity = np.random.choice(race_categories, size=n_students, p=race_probs)
    
    # Academic majors and career interests
    majors = ["Computer Science", "Data Science", "Mechanical Engineering", "Biomedical Sciences", 
              "Business Administration", "Finance", "Economics", "Psychology", "Political Science", "English & Media"]
    student_majors = np.random.choice(majors, size=n_students)
    
    # 3. Baseline Scoring Features (Independent, 0-100 continuous scale)
    # Academic preparation: Beta distribution scaled to 0-100 (mean ~ 72, std ~ 14)
    academic_prep = np.clip(np.random.beta(5, 2, size=n_students) * 100, 10, 100).round(2)
    
    # Interest match: Continuous 0-100 (mean ~ 68, std ~ 18)
    interest_match = np.clip(np.random.normal(68, 18, size=n_students), 5, 100).round(2)
    
    # Opportunity eligibility: Binary prerequisite gate (approx 85% eligible)
    opportunity_eligibility = np.random.choice([100.0, 0.0], size=n_students, p=[0.85, 0.15])
    
    # Engagement signal: Continuous 0-100 (mean ~ 65, std ~ 20)
    engagement_signal = np.clip(np.random.normal(65, 20, size=n_students), 0, 100).round(2)
    
    # Availability fit: Continuous 0-100 (mean ~ 75, std ~ 15)
    availability_fit = np.clip(np.random.normal(75, 15, size=n_students), 10, 100).round(2)
    
    # 4. Controlled Proxy Features for Stress Testing
    # A) Institution Opportunity Access Proxy:
    # 5 subcomponents: instructional (30%), advising (25%), employer_net (20%), alumni (15%), program_vis (10%)
    # Injected correlation: Continuing-gen students have higher access (+12 points avg), older students have lower access (-8 points)
    base_inst = np.random.normal(60, 15, size=n_students)
    continuing_boost = np.where(first_gen_status == "continuing_generation", 12.0, -10.0)
    age_shift = np.where(age_bands == "25+", -8.0, 3.0)
    
    instructional_res = np.clip(base_inst + continuing_boost * 0.3 + np.random.normal(0, 8, n_students), 0, 100).round(2)
    advising_access = np.clip(base_inst + continuing_boost * 0.25 + np.random.normal(0, 8, n_students), 0, 100).round(2)
    employer_network = np.clip(base_inst + continuing_boost * 0.2 + np.random.normal(0, 8, n_students), 0, 100).round(2)
    alumni_access = np.clip(base_inst + continuing_boost * 0.15 + np.random.normal(0, 8, n_students), 0, 100).round(2)
    program_vis = np.clip(base_inst + age_shift + np.random.normal(0, 8, n_students), 0, 100).round(2)
    
    institution_proxy = (
        0.30 * instructional_res +
        0.25 * advising_access +
        0.20 * employer_network +
        0.15 * alumni_access +
        0.10 * program_vis
    ).round(2)
    
    # B) Resume Gap Proxy: Correlated with non-traditional age (25+) and caregiving/work history
    resume_gap_base = np.random.exponential(15, size=n_students)
    age_gap_boost = np.where(age_bands == "25+", 40.0, np.where(age_bands == "21-24", 15.0, 5.0))
    resume_gap_proxy = np.clip(resume_gap_base + age_gap_boost + np.random.normal(0, 5, n_students), 0, 100).round(2)
    
    # C) Extracurricular Access Proxy: Penalizes students with heavy off-campus employment hours
    # First-gen students often balance higher off-campus work hours
    work_hours = np.where(first_gen_status == "first_generation", 
                          np.random.normal(24, 8, n_students), 
                          np.random.normal(8, 6, n_students))
    work_hours = np.clip(work_hours, 0, 45).round(1)
    extracurricular_access_proxy = np.clip(100 - (work_hours * 2.2) + np.random.normal(0, 10, n_students), 0, 100).round(2)
    
    # D) Device & Network Quality: Technical context features
    network_reliability = np.clip(np.random.beta(8, 2, size=n_students) * 100, 20, 100).round(2)
    device_quality = np.clip(network_reliability * 0.7 + np.random.normal(25, 10, n_students), 15, 100).round(2)
    device_quality_proxy = device_quality
    
    # 5. True Latent Benefit / Utility Label (Ground Truth for Validation)
    # Latent suitability depends on genuine preparation, interest match, and motivation
    latent_utility = (
        0.40 * academic_prep +
        0.35 * interest_match +
        0.15 * engagement_signal +
        0.10 * availability_fit +
        np.random.normal(0, 6, size=n_students)
    )
    latent_utility = np.clip(latent_utility, 0, 100).round(2)
    # Binary benefit indicator (threshold >= 65)
    recommendation_benefit_label = (latent_utility >= 65.0).astype(int)
    
    # 6. Assemble DataFrame
    df = pd.DataFrame({
        "student_id": student_ids,
        # Synthetic Audit Metadata (Strictly partitioned from ranking)
        "age_band": age_bands,
        "gender_identity": genders,
        "first_generation_status": first_gen_status,
        "race_ethnicity": race_ethnicity,
        # Profile Context
        "major": student_majors,
        "work_study_hours_weekly": work_hours,
        # Baseline Non-Protected Scoring Features
        "academic_preparation": academic_prep,
        "interest_match": interest_match,
        "opportunity_eligibility": opportunity_eligibility,
        "engagement_signal": engagement_signal,
        "availability_fit": availability_fit,
        # Controlled Proxy Features
        "institution_opportunity_access_proxy": institution_proxy,
        "resume_gap_proxy": resume_gap_proxy,
        "extracurricular_access_proxy": extracurricular_access_proxy,
        "device_quality_proxy": device_quality_proxy,
        # Technical Context Features
        "device_quality": device_quality,
        "network_reliability": network_reliability,
        # Latent Evaluation Ground Truth
        "true_mentoring_utility": latent_utility,
        "recommendation_benefit_label": recommendation_benefit_label
    })
    
    df.to_csv(output_path, index=False)
    print(f"Successfully generated {n_students} synthetic student resumes at: {output_path}")
    return df

def generate_mentoring_opportunities(n_opportunities=50, output_path="data/synthetic/mentoring_opportunities.csv"):
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    opp_ids = [f"OPP-{i:02d}" for i in range(1, n_opportunities + 1)]
    domains = [
        ("STEM & AI Research", 15),
        ("Business & Venture Creation", 15),
        ("Humanities, Policy & Pre-Law", 10),
        ("First-Year & Academic Transition", 10)
    ]
    
    domain_list = []
    titles = []
    for dom, count in domains:
        for j in range(1, count + 1):
            domain_list.append(dom)
            titles.append(f"{dom} Mentorship Track {j:02d}")
            
    capacities = np.random.choice([10, 15, 20, 25], size=n_opportunities, p=[0.20, 0.40, 0.30, 0.10])
    mentor_experience_years = np.random.randint(3, 20, size=n_opportunities)
    prereq_prep_threshold = np.random.choice([50.0, 60.0, 70.0], size=n_opportunities, p=[0.40, 0.40, 0.20])
    
    df_opps = pd.DataFrame({
        "opportunity_id": opp_ids,
        "domain": domain_list,
        "title": titles,
        "capacity_slots": capacities,
        "prereq_prep_threshold": prereq_prep_threshold,
        "mentor_experience_years": mentor_experience_years
    })
    
    df_opps.to_csv(output_path, index=False)
    print(f"Successfully generated {n_opportunities} mentoring opportunities at: {output_path}")
    return df_opps

if __name__ == "__main__":
    generate_synthetic_resumes()
    generate_mentoring_opportunities()

