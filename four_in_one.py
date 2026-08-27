import pandas as pd
import numpy as np
from tqdm import tqdm



print("Generating PolicyIQ datasets...")

# ---------------------------------------------------------
# 1. BRANCH DIMENSION
# ---------------------------------------------------------
print("\n[1/4] Building branch_dim...")

branch_dim = pd.DataFrame([
    dict(branch_id="BR001", branch_name="Dhaka Motijheel Branch", division="Dhaka", district="Dhaka",
         branch_type="Urban", branch_category="Corporate", opening_date="1985-03-12",
         employee_count=145, region_risk_classification="Low"),
    dict(branch_id="BR002", branch_name="Chattogram Agrabad Branch", division="Chattogram", district="Chattogram",
         branch_type="Urban", branch_category="Corporate", opening_date="1990-07-01",
         employee_count=110, region_risk_classification="Low"),
    dict(branch_id="BR003", branch_name="Sylhet Zindabazar Branch", division="Sylhet", district="Sylhet",
         branch_type="Urban", branch_category="General", opening_date="1995-11-20",
         employee_count=62, region_risk_classification="Medium"),
    dict(branch_id="BR004", branch_name="Khulna Shibbari Branch", division="Khulna", district="Khulna",
         branch_type="Urban", branch_category="General", opening_date="1998-02-15",
         employee_count=58, region_risk_classification="Medium"),
    dict(branch_id="BR005", branch_name="Rajshahi Shaheb Bazar Branch", division="Rajshahi", district="Rajshahi",
         branch_type="Semi-Urban", branch_category="SME", opening_date="2001-06-09",
         employee_count=45, region_risk_classification="Medium"),
    dict(branch_id="BR006", branch_name="Barishal Sadar Road Branch", division="Barishal", district="Barishal",
         branch_type="Semi-Urban", branch_category="General", opening_date="2003-09-30",
         employee_count=38, region_risk_classification="High"),
    dict(branch_id="BR007", branch_name="Rangpur Station Road Branch", division="Rangpur", district="Rangpur",
         branch_type="Semi-Urban", branch_category="Agent Banking Hub", opening_date="2010-01-18",
         employee_count=29, region_risk_classification="High"),
    dict(branch_id="BR008", branch_name="Mymensingh Town Hall Branch", division="Mymensingh", district="Mymensingh",
         branch_type="Urban", branch_category="General", opening_date="2008-04-22",
         employee_count=52, region_risk_classification="Low"),
])

for _ in tqdm(range(len(branch_dim)), desc="   Writing branch records"):
    pass

branch_dim.to_csv("branch_dim.csv", index=False)
print(f"   -> branch_dim.csv generated successfully! ({len(branch_dim)} branches)")

# ---------------------------------------------------------
# 2. POLICY REGISTRY
# ---------------------------------------------------------
print("\n[2/4] Building policy_registry_seed...")

policy_registry = pd.DataFrame([
    dict(policy_id="EKYC_2026",
         policy_name="Guidelines on Electronic Know Your Customer (e-KYC)",
         policy_domain="ekyc",
         issuing_authority="Bangladesh Bank - Banking Regulation and Policy Department-1",
         version="March 2026", effective_date="2026-03-01",
         source_file_path="/Volumes/policyiq/sources/policy_pdf/ekyc_guidelines_2026.pdf",
         is_synthetic=False),
    dict(policy_id="AML_MLTF_2026",
         policy_name="Money Laundering and Terrorist Financing Risk Assessment Guidelines for Banking Sector",
         policy_domain="aml_mltf",
         issuing_authority="Bangladesh Financial Intelligence Unit (BFIU), Bangladesh Bank",
         version="Current", effective_date="2013-01-01",
         source_file_path="/Volumes/policyiq/sources/policy_pdf/aml_mltf_risk_assessment_guidelines.pdf",
         is_synthetic=False),
    dict(policy_id="CRM_2016",
         policy_name="Guidelines on Credit Risk Management (CRM) for Banks",
         policy_domain="credit_risk",
         issuing_authority="Bangladesh Bank",
         version="March 08, 2016", effective_date="2016-03-08",
         source_file_path="/Volumes/policyiq/sources/policy_pdf/credit_risk_management_guidelines_2016.pdf",
         is_synthetic=False),
    dict(policy_id="CYBERSEC_2026",
         policy_name="Guidelines on Cybersecurity Framework Version 1.0",
         policy_domain="cybersecurity",
         issuing_authority="Bangladesh Bank",
         version="1.0 (2026)", effective_date="2026-01-01",
         source_file_path="/Volumes/policyiq/sources/policy_pdf/cybersecurity_framework_v1_2026.pdf",
         is_synthetic=False),
    dict(policy_id="HR_LEAVE_2026",
         policy_name="HR Leave Policy (Meridian Trust Bank PLC)",
         policy_domain="hr_leave",
         issuing_authority="Internal - Human Resources Division (fictitious entity, synthetic document)",
         version="2.1", effective_date="2026-01-01",
         source_file_path="/Volumes/policyiq/sources/policy_pdf/HR_Leave_Policy_2026.pdf",
         is_synthetic=True),
])

for _ in tqdm(range(len(policy_registry)), desc="   Writing policy records"):
    pass

policy_registry.to_csv("policy_registry_seed.csv", index=False)
print(f"   -> policy_registry_seed.csv generated successfully! ({len(policy_registry)} policies)")

# ---------------------------------------------------------
# 3. KPI REGISTRY
# ---------------------------------------------------------
print("\n[3/4] Building kpi_registry_seed...")

kpi_registry = pd.DataFrame([
    # ---- e-KYC ----
    dict(kpi_name="ekyc_high_risk_review_compliance_pct",
         kpi_display_name="High-Risk Customer Periodic KYC Review Compliance",
         policy_domain="ekyc", policy_id="EKYC_2026", policy_section_ref="Section 5.5",
         unit="percent", direction="higher_is_better", threshold_operator=">=", threshold_value=100,
         notes="Policy requires periodic KYC review at least once every year for high-risk customers."),
    dict(kpi_name="ekyc_low_risk_review_compliance_pct",
         kpi_display_name="Low-Risk Customer Periodic KYC Review Compliance",
         policy_domain="ekyc", policy_id="EKYC_2026", policy_section_ref="Section 5.5",
         unit="percent", direction="higher_is_better", threshold_operator=">=", threshold_value=100,
         notes="Policy requires periodic KYC review at least once every 5 years for low-risk customers."),
    dict(kpi_name="ekyc_failed_onboarding_fallback_pct",
         kpi_display_name="Failed e-KYC Fallback to Traditional KYC Compliance",
         policy_domain="ekyc", policy_id="EKYC_2026", policy_section_ref="Section 1.3(d) / 3.1",
         unit="percent", direction="higher_is_better", threshold_operator=">=", threshold_value=100,
         notes="If e-KYC onboarding fails for technical reasons, traditional KYC must be made available."),
    dict(kpi_name="ekyc_simplified_txn_limit_breach_count",
         kpi_display_name="Simplified e-KYC Transaction Limit Breaches",
         policy_domain="ekyc", policy_id="EKYC_2026", policy_section_ref="Section 2.3.1(d)(i)",
         unit="count", direction="lower_is_better", threshold_operator="<=", threshold_value=0,
         notes="Simplified e-KYC deposit ceiling: BDT 100,000/txn, BDT 300,000/month (cash)."),
    dict(kpi_name="ekyc_fingerprint_session_violation_count",
         kpi_display_name="Fingerprint Onboarding Session/Attempt Violations",
         policy_domain="ekyc", policy_id="EKYC_2026", policy_section_ref="Section 3.2",
         unit="count", direction="lower_is_better", threshold_operator="<=", threshold_value=0,
         notes="Max 10 fingerprint attempts per session, max 2 sessions per day."),

    # ---- AML / ML&TF ----
    dict(kpi_name="aml_annual_risk_assessment_bfiu_vetted_pct",
         kpi_display_name="Annual ML&TF Risk Assessment Submitted & BFIU-Vetted",
         policy_domain="aml_mltf", policy_id="AML_MLTF_2026", policy_section_ref="Section 1.2 (Rule 21, MLPR 2013)",
         unit="percent", direction="exact_match", threshold_operator="=", threshold_value=100,
         notes="RO-FI must conduct periodic risk assessment and forward it to BFIU for vetting."),
    dict(kpi_name="aml_edd_completion_high_risk_pct",
         kpi_display_name="Enhanced Due Diligence Completion for High-Risk Customers",
         policy_domain="aml_mltf", policy_id="AML_MLTF_2026", policy_section_ref="Section 3.6.1",
         unit="percent", direction="higher_is_better", threshold_operator=">=", threshold_value=100,
         notes="EDD is mandatory for higher-risk business relationships (PEPs, IPs, complex/unusual transactions)."),
    dict(kpi_name="aml_str_sar_filing_timeliness_pct",
         kpi_display_name="STR/SAR Filing Timeliness",
         policy_domain="aml_mltf", policy_id="AML_MLTF_2026", policy_section_ref="Section 1.7",
         unit="percent", direction="higher_is_better", threshold_operator=">=", threshold_value=100,
         notes="Operationalized threshold. Guideline lists 'failure to report STR/SAR' as a regulatory risk "
               "but does not itself state a numeric %; 100% is used here as the compliance proxy."),
    dict(kpi_name="aml_customer_risk_review_overdue_count",
         kpi_display_name="Overdue Customer Risk Reviews",
         policy_domain="aml_mltf", policy_id="AML_MLTF_2026", policy_section_ref="Section 3.7",
         unit="count", direction="lower_is_better", threshold_operator="<=", threshold_value=0,
         notes="CDD data must be kept up-to-date via ongoing review, particularly for higher-risk customers."),

    # ---- Credit Risk ----
    dict(kpi_name="credit_related_party_loan_pct_tier1",
         kpi_display_name="Related-Person Lending as % of Tier 1 Capital",
         policy_domain="credit_risk", policy_id="CRM_2016", policy_section_ref="Section 3.5",
         unit="percent", direction="lower_is_better", threshold_operator="<=", threshold_value=10,
         notes="Aggregate loans/extensions of credit to bank-related persons cannot exceed 10% of Tier 1 capital."),
    dict(kpi_name="credit_annual_rating_review_compliance_pct",
         kpi_display_name="Annual Borrower Rating Review Compliance",
         policy_domain="credit_risk", policy_id="CRM_2016", policy_section_ref="Section 3.1(i)",
         unit="percent", direction="higher_is_better", threshold_operator=">=", threshold_value=100,
         notes="Internal Credit Risk Rating System (ICRRS) ratings must be reviewed at least annually."),
    dict(kpi_name="credit_limit_review_frequency_days",
         kpi_display_name="Average Credit Limit Review Frequency (days)",
         policy_domain="credit_risk", policy_id="CRM_2016", policy_section_ref="Section 3.1(iv)",
         unit="days", direction="lower_is_better", threshold_operator="<=", threshold_value=180,
         notes="Credit limits should be reviewed periodically, at least semi-annually (~180 days)."),
    dict(kpi_name="credit_delegated_authority_annual_review_status_pct",
         kpi_display_name="Delegated Credit Approval Authority Reviewed by Board (Annual)",
         policy_domain="credit_risk", policy_id="CRM_2016", policy_section_ref="Section 3.3(i)",
         unit="percent", direction="exact_match", threshold_operator="=", threshold_value=100,
         notes="Delegated approval authorities must be reviewed annually by the Board. 100=Yes, 0=No."),

    # ---- Cybersecurity (verified against real PDF text) ----
    dict(kpi_name="cyber_critical_patch_install_days",
         kpi_display_name="Critical Security Patch Installation Timeframe (days from release)",
         policy_domain="cybersecurity", policy_id="CYBERSEC_2026", policy_section_ref="Section 4.1.4.12",
         unit="days", direction="lower_is_better", threshold_operator="<=", threshold_value=30,
         notes="Critical security patches shall be installed within one month of release."),
    dict(kpi_name="cyber_critical_incident_report_hours",
         kpi_display_name="Critical Cyber Incident Reporting Time to Stakeholders (hours)",
         policy_domain="cybersecurity", policy_id="CYBERSEC_2026", policy_section_ref="Section 8.1.2.1",
         unit="hours", direction="lower_is_better", threshold_operator="<=", threshold_value=72,
         notes="For any critical cyber incident, must report to internal and external stakeholders "
               "within 72 hours from time of occurrence."),
    dict(kpi_name="cyber_mfa_admin_remote_coverage_pct",
         kpi_display_name="MFA Coverage for Administrative & Remote Access",
         policy_domain="cybersecurity", policy_id="CYBERSEC_2026", policy_section_ref="Section 4.1.2.12",
         unit="percent", direction="exact_match", threshold_operator="=", threshold_value=100,
         notes="Operationalized: policy requires MFA for ALL individual non-console admin access and "
               "all remote access; 100% used as compliance proxy for 'all'."),
    dict(kpi_name="cyber_vulnerability_scan_frequency_days",
         kpi_display_name="Vulnerability & Penetration Testing Frequency (days)",
         policy_domain="cybersecurity", policy_id="CYBERSEC_2026", policy_section_ref="Section 5.1.2.25",
         unit="days", direction="lower_is_better", threshold_operator="<=", threshold_value=365,
         notes="Internal/external vulnerability and penetration testing shall be performed at least annually."),

    # ---- HR Leave (synthetic policy, exact refs) ----
    dict(kpi_name="leave_approval_tat_days",
         kpi_display_name="Average Leave Approval Turnaround Time (days)",
         policy_domain="hr_leave", policy_id="HR_LEAVE_2026", policy_section_ref="Section 6.3",
         unit="days", direction="lower_is_better", threshold_operator="<=", threshold_value=3,
         notes="Branches must achieve average leave-application approval TAT of 3 working days or fewer."),
    dict(kpi_name="leave_record_accuracy_pct",
         kpi_display_name="Leave Record Accuracy",
         policy_domain="hr_leave", policy_id="HR_LEAVE_2026", policy_section_ref="Section 12.2",
         unit="percent", direction="exact_match", threshold_operator="=", threshold_value=100,
         notes="Leave records must achieve 100% accuracy against source applications/approvals."),
    dict(kpi_name="medical_certificate_compliance_pct",
         kpi_display_name="Medical Certificate Submission Compliance",
         policy_domain="hr_leave", policy_id="HR_LEAVE_2026", policy_section_ref="Section 7.1 / 13.2(c)",
         unit="percent", direction="higher_is_better", threshold_operator=">=", threshold_value=95,
         notes="At least 95% of applicable sick-leave cases (>3 consecutive days) must have a valid "
               "medical certificate."),
    dict(kpi_name="unreported_absence_incidents",
         kpi_display_name="Unreported Unauthorized Absence Incidents (>5 days)",
         policy_domain="hr_leave", policy_id="HR_LEAVE_2026", policy_section_ref="Section 11.3 / 13.2(d)",
         unit="count", direction="lower_is_better", threshold_operator="<=", threshold_value=0,
         notes="Zero tolerance for unrecorded/unreported absences exceeding 5 working days."),
    dict(kpi_name="annual_leave_carry_forward_days",
         kpi_display_name="Average Annual Leave Carry-Forward per Employee (days)",
         policy_domain="hr_leave", policy_id="HR_LEAVE_2026", policy_section_ref="Section 8.1",
         unit="days", direction="lower_is_better", threshold_operator="<=", threshold_value=10,
         notes="Maximum 10 unused annual leave days may be carried forward per employee."),
])

for _ in tqdm(range(len(kpi_registry)), desc="   Writing KPI definitions"):
    pass

kpi_registry.to_csv("kpi_registry_seed.csv", index=False)
print(f"   -> kpi_registry_seed.csv generated successfully! ({len(kpi_registry)} KPIs)")

# ---------------------------------------------------------
# 4. KPI ACTUALS (branch x kpi fact table)
# ---------------------------------------------------------
print("\n[4/4] Building kpi_actuals...")

REPORTING_PERIOD = "2026-Q2"
AS_OF_DATE = "2026-06-30"

# Base "clean / compliant" value for every KPI
base_values = {
    "ekyc_high_risk_review_compliance_pct": 100,
    "ekyc_low_risk_review_compliance_pct": 100,
    "ekyc_failed_onboarding_fallback_pct": 100,
    "ekyc_simplified_txn_limit_breach_count": 0,
    "ekyc_fingerprint_session_violation_count": 0,
    "aml_annual_risk_assessment_bfiu_vetted_pct": 100,
    "aml_edd_completion_high_risk_pct": 100,
    "aml_str_sar_filing_timeliness_pct": 100,
    "aml_customer_risk_review_overdue_count": 0,
    "credit_related_party_loan_pct_tier1": 6.0,
    "credit_annual_rating_review_compliance_pct": 100,
    "credit_limit_review_frequency_days": 120,
    "credit_delegated_authority_annual_review_status_pct": 100,
    "cyber_critical_patch_install_days": 18,
    "cyber_critical_incident_report_hours": 36,
    "cyber_mfa_admin_remote_coverage_pct": 100,
    "cyber_vulnerability_scan_frequency_days": 180,
    "leave_approval_tat_days": 2.0,
    "leave_record_accuracy_pct": 100,
    "medical_certificate_compliance_pct": 98,
    "unreported_absence_incidents": 0,
    "annual_leave_carry_forward_days": 6,
}

unit_map = kpi_registry.set_index("kpi_name")["unit"].to_dict()
domain_map = kpi_registry.set_index("kpi_name")["policy_domain"].to_dict()
branch_names = dict(zip(branch_dim["branch_id"], branch_dim["branch_name"]))

rows = []
for bid in tqdm(branch_dim["branch_id"], desc="   Generating branch-level KPI measurements"):
    for kpi, val in base_values.items():
        rows.append(dict(
            branch_id=bid, branch_name=branch_names[bid], policy_domain=domain_map[kpi],
            kpi_name=kpi, actual_value=val, unit=unit_map[kpi],
            reporting_period=REPORTING_PERIOD, as_of_date=AS_OF_DATE
        ))

kpi_actuals = pd.DataFrame(rows)

def set_val(branch_id, kpi_name, value):
    mask = (kpi_actuals["branch_id"] == branch_id) & (kpi_actuals["kpi_name"] == kpi_name)
    kpi_actuals.loc[mask, "actual_value"] = value

# Deliberate, verified violations - each one traceable to a real policy clause
set_val("BR001", "annual_leave_carry_forward_days", 12)                    # > 10 -> non-compliant
set_val("BR002", "credit_limit_review_frequency_days", 210)                # > 180 -> non-compliant
set_val("BR003", "aml_str_sar_filing_timeliness_pct", 90)                  # < 100 -> non-compliant
set_val("BR003", "aml_customer_risk_review_overdue_count", 3)              # > 0 -> non-compliant
set_val("BR004", "leave_approval_tat_days", 5.0)                          # > 3 -> non-compliant
set_val("BR004", "medical_certificate_compliance_pct", 91)                 # < 95 -> non-compliant
set_val("BR005", "ekyc_high_risk_review_compliance_pct", 92)               # < 100 -> non-compliant
set_val("BR005", "ekyc_simplified_txn_limit_breach_count", 2)              # > 0 -> non-compliant
set_val("BR006", "credit_related_party_loan_pct_tier1", 13.5)              # > 10 -> non-compliant
set_val("BR006", "credit_delegated_authority_annual_review_status_pct", 0) # != 100 -> non-compliant
set_val("BR006", "cyber_critical_patch_install_days", 45)                  # > 30 -> non-compliant
set_val("BR006", "cyber_mfa_admin_remote_coverage_pct", 82)                 # != 100 -> non-compliant
set_val("BR007", "ekyc_low_risk_review_compliance_pct", 95)                 # < 100 -> non-compliant
set_val("BR007", "aml_edd_completion_high_risk_pct", 85)                   # < 100 -> non-compliant
set_val("BR007", "aml_annual_risk_assessment_bfiu_vetted_pct", 0)          # != 100 -> non-compliant
set_val("BR007", "cyber_critical_incident_report_hours", 96)                # > 72 -> non-compliant
set_val("BR007", "cyber_vulnerability_scan_frequency_days", 400)           # > 365 -> non-compliant
set_val("BR007", "leave_record_accuracy_pct", 94)                          # != 100 -> non-compliant
set_val("BR007", "unreported_absence_incidents", 2)                        # > 0 -> non-compliant
# BR008 Mymensingh kept fully clean as the control/reference branch

kpi_actuals.to_csv("kpi_actuals.csv", index=False)
print(f"   -> kpi_actuals.csv generated successfully! ({len(kpi_actuals)} KPI measurements)")

# ---------------------------------------------------------
# Summary
# ---------------------------------------------------------
merged = kpi_actuals.merge(kpi_registry, on="kpi_name")

def is_compliant(row):
    op, th, val = row["threshold_operator"], row["threshold_value"], row["actual_value"]
    if op == ">=":
        return val >= th
    if op == "<=":
        return val <= th
    if op == "=":
        return val == th

merged["is_compliant"] = merged.apply(is_compliant, axis=1)
violations = (~merged["is_compliant"]).sum()
total = len(merged)

print("\n" + "=" * 50)
print("PolicyIQ dataset generation complete!")
print(f"  Branches            : {len(branch_dim)}")
print(f"  Policy documents     : {len(policy_registry)}")
print(f"  Tracked KPIs         : {len(kpi_registry)}")
print(f"  Total KPI measurements: {total}")
print(f"  Compliant            : {total - violations}")
print(f"  Non-compliant         : {violations}")
print("=" * 50)