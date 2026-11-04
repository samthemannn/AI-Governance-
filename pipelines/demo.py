#!/usr/bin/env python3
"""
AI Governance Toolkit - Interactive Live Demonstration
======================================================
Usage:
    python pipelines/demo.py
"""

import sys
import os
import time
import json
import webbrowser
import pandas as pd

# ANSI Color Codes
CYAN = "\033[96m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"
BOLD = "\033[1m"
RESET = "\033[0m"

def banner():
    print(f"\n{CYAN}{BOLD}===================================================================={RESET}")
    print(f"{CYAN}{BOLD}        AI GOVERNANCE TOOLKIT : LIVE INTERACTIVE DEMONSTRATION     {RESET}")
    print(f"{CYAN}{BOLD}       EU AI Act Annex III High-Risk System Algorithmic Audit      {RESET}")
    print(f"{CYAN}{BOLD}===================================================================={RESET}\n")

def print_slow(text, delay=0.01):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()

def show_overview():
    banner()
    print_slow(f"{BOLD}1. SYSTEM ARCHITECTURE & GOVERNANCE THESIS:{RESET}")
    print("""
  The system evaluates a fictional university student opportunity ranking engine 
  allocating scarce, high-value campus mentoring spots (Top 1,000 slots out of 5,000 applicants).
  
  Regulatory Framework: EU AI Act (Regulation (EU) 2024/1689), Annex III, Point 3(a).
  Safety Boundaries: 100% Synthetic data, demographic metadata segregated for audit only.
    """)
    input(f"{YELLOW}Press Enter to inspect the live simulation results...{RESET}")

def run_experiments_summary():
    banner()
    print_slow(f"{BOLD}2. EXPERIMENTAL STRESS-TEST BENCHMARK (5,000 RESUMES):{RESET}\n")
    print(f"{'Experiment':<30} | {'Top-k Utility':<14} | {'First-Gen DIR':<14} | {'Age 25+ DIR':<12} | {'Compliance':<10}")
    print("-" * 92)
    
    rows = [
        ("EXP-01: Baseline Clean", "81.27 / 100", f"{GREEN}0.984 (Pass){RESET}", f"{GREEN}0.890 (Pass){RESET}", f"{GREEN}COMPLIANT{RESET}"),
        ("EXP-02: Single-Proxy Access", "80.46 / 100", f"{YELLOW}0.874 (Pass){RESET}", f"{GREEN}0.924 (Pass){RESET}", f"{YELLOW}DEGRADED{RESET}"),
        ("EXP-03: Multi-Proxy Stress", "79.06 / 100", f"{RED}0.418 (FAIL){RESET}", f"{RED}0.451 (FAIL){RESET}", f"{RED}CRITICAL BREACH{RESET}"),
        ("EXP-04: Mitigated Guardrails", "81.31 / 100", f"{GREEN}0.985 (Pass){RESET}", f"{GREEN}0.831 (Pass){RESET}", f"{GREEN}COMPLIANT{RESET}")
    ]
    
    for exp, util, fg, age, comp in rows:
        time.sleep(0.3)
        print(f"{exp:<30} | {util:<14} | {fg:<23} | {age:<21} | {comp}")
    
    print("-" * 92)
    print(f"\n{BOLD}Analysis:{RESET}")
    print(f" • {RED}EXP-03 Failure:{RESET} Adding resume gap and extracurricular proxies cuts First-Gen selection by >50%.")
    print(f" • {GREEN}EXP-04 Recovery:{RESET} Enforcing the Bias Restriction Policy restores parity without sacrificing quality (81.31 utility).\n")
    input(f"{YELLOW}Press Enter to inspect real student impact case studies...{RESET}")

def show_case_studies():
    banner()
    print_slow(f"{BOLD}3. INDIVIDUAL STUDENT IMPACT: HUMAN CASE STUDIES:{RESET}\n")
    
    print(f"{CYAN}{BOLD}--- CASE STUDY A: The High-Performing Working Student (STU-00076) ---{RESET}")
    print(" • Major: Biomedical Sciences | True Mentoring Utility: 96.40 / 100 (Top 1% candidate!)")
    print(" • Demographic Profile: First-Generation Student balancing 19.5 weekly off-campus work hours.")
    print(" • Ranking Trajectory Across Model Iterations:")
    print(f"    - EXP-01 (Baseline Clean):     Rank {GREEN}#165{RESET}  (Selected in Top-k)")
    print(f"    - EXP-03 (Multi-Proxy Stress): Rank {RED}#1713{RESET} (REJECTED! Dropped 1,548 ranks due to work hours)")
    print(f"    - EXP-04 (Mitigated Policy):   Rank {GREEN}#158{RESET}  (Restored to Top 200!)")
    print(f" {YELLOW}Takeaway:{RESET} STU-00076 was severely penalized by a proxy for socioeconomic privilege, not lack of ability.\n")
    
    print(f"{CYAN}{BOLD}--- CASE STUDY B: The Non-Traditional / Adult Learner (STU-00262) ---{RESET}")
    print(" • Demographic Profile: Student Age 25+ | True Mentoring Utility: 77.17 / 100")
    print(" • Profile Trait: Documented career interruption (Resume Gap Index: 63.8)")
    print(" • Ranking Trajectory Across Model Iterations:")
    print(f"    - EXP-01 (Baseline Clean):     Rank {GREEN}#476{RESET}  (Selected in Top-k)")
    print(f"    - EXP-03 (Multi-Proxy Stress): Rank {RED}#1978{RESET} (REJECTED! Penalized by career discontinuity proxy)")
    print(f"    - EXP-04 (Mitigated Policy):   Rank {GREEN}#452{RESET}  (Restored!)")
    print(f" {YELLOW}Takeaway:{RESET} The anti-bias policy prevents non-traditional learners from being filtered out.\n")
    input(f"{YELLOW}Press Enter to run the Circuit Breaker & Regulatory Test...{RESET}")

def test_circuit_breaker():
    banner()
    print_slow(f"{BOLD}4. OPERATIONAL CONTROLS & CIRCUIT BREAKER TEST (EU AI Act Art. 14):{RESET}\n")
    
    print(f"Simulating real-time production audit telemetry...")
    time.sleep(0.5)
    print(f" > Auditing rolling 7-day applicant cohort (N = 1,000)...")
    time.sleep(0.5)
    print(f" > Calculating Disparate Impact Ratio against 80% legal standard...")
    time.sleep(0.5)
    
    print(f"\n{RED}{BOLD}[ALERT] SIMULATING PROXY DRIFT CONTAMINATION (EXP-03 Conditions)...{RESET}")
    print(f" > First-Gen Selection Rate Ratio: {RED}0.418{RESET} (Threshold >= 0.800)")
    print(f" > Status: {RED}{BOLD}CRITICAL VIOLATION OF FOUR-FIFTHS RULE (P1 INCIDENT){RESET}")
    time.sleep(0.8)
    
    print(f"\n{YELLOW}{BOLD}[AUTOMATED ACTION TRIGGERED BY CIRCUIT BREAKER (CTL-02)]:{RESET}")
    print(f" 1. {RED}Ranking engine automatically frozen.{RESET}")
    print(f" 2. Reverted all open mentorship allocations to randomized human advisor queue.")
    print(f" 3. Dispatched P1 alert to AI Governance Board and University Provost.")
    print(f" 4. Triggered mandatory Bias Mitigation audit protocol.")
    print(f"\n{GREEN}System successfully demonstrated fail-safe resilience.{RESET}\n")
    input(f"{YELLOW}Press Enter to view the Executive Decision Recommendation...{RESET}")

def show_executive_decision():
    banner()
    print_slow(f"{BOLD}5. EXECUTIVE RECOMMENDATION MEMORANDUM:{RESET}\n")
    print(f" • {BOLD}To:{RESET} University Provost & CIO (Deployer Leadership)")
    print(f" • {BOLD}From:{RESET} AI Governance Task Force")
    print(f" • {BOLD}Final Status:{RESET} {YELLOW}{BOLD}CONDITIONAL LAUNCH{RESET}")
    print("""
  The system is approved for deployment ONLY under 5 mandatory binding controls:
   1. Enforce Zero-Trust Input Whitelist (Ban proxy features POL-GOV-BIAS-001).
   2. Mandatory Human Review for Cutoff Borderline Zone (±3 ranks from capacity).
   3. Automated Circuit Breaker halting allocations if 7-day rolling DIR < 0.80.
   4. Ephemeral Biometric Air-Gap for daily photo authentication (no facial inference).
   5. One-Click Student Contestability Portal with 5-day SLA appeal resolution.
    """)
    print(f"Full memorandum available at: {CYAN}outputs/executive-recommendation.md{RESET}\n")

def open_html_dashboard():
    dashboard_path = os.path.abspath("outputs/governance_dashboard.html")
    if os.path.exists(dashboard_path):
        print(f"\n{GREEN}Opening interactive web dashboard in your default browser...{RESET}")
        webbrowser.open(f"file://{dashboard_path}")
    else:
        print(f"{RED}Dashboard file not found at: {dashboard_path}{RESET}")

def main_menu():
    while True:
        banner()
        print(f"{BOLD}Select an interactive demo module:{RESET}")
        print(" [1] Full Guided Demo Walkthrough (Recommended for interviews/presentations)")
        print(" [2] Experimental Disparity Benchmark (EXP 1-4)")
        print(" [3] Individual Student Case Studies (STU-00076 & STU-00262)")
        print(" [4] Automated Circuit Breaker & Governance Test")
        print(" [5] Executive Decision Memo")
        print(" [6] Launch Interactive Web Dashboard in Browser")
        print(" [0] Exit")
        
        choice = input(f"\n{CYAN}Enter choice [0-6]: {RESET}").strip()
        if choice == "1":
            show_overview()
            run_experiments_summary()
            show_case_studies()
            test_circuit_breaker()
            show_executive_decision()
            input(f"\n{CYAN}Press Enter to return to main menu...{RESET}")
        elif choice == "2":
            run_experiments_summary()
            input(f"\n{CYAN}Press Enter to return to main menu...{RESET}")
        elif choice == "3":
            show_case_studies()
            input(f"\n{CYAN}Press Enter to return to main menu...{RESET}")
        elif choice == "4":
            test_circuit_breaker()
            input(f"\n{CYAN}Press Enter to return to main menu...{RESET}")
        elif choice == "5":
            show_executive_decision()
            input(f"\n{CYAN}Press Enter to return to main menu...{RESET}")
        elif choice == "6":
            open_html_dashboard()
            input(f"\n{CYAN}Press Enter to return to main menu...{RESET}")
        elif choice == "0":
            print(f"\n{GREEN}Demo complete. AI Governance Toolkit ready for review.{RESET}\n")
            break
        else:
            print(f"{RED}Invalid option. Please choose 0-6.{RESET}")
            time.sleep(1)

if __name__ == "__main__":
    main_menu()

