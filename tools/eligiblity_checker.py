from agents import Agent,Runner,trace,function_tool 
# tools/eligibility_checker.py

@function_tool
def check_loan_eligibility(
    monthly_income,
    existing_emi,
    credit_score,
    employment_type,
    age
):
    """
    Basic loan eligibility checker.
    """

    reasons = []

    # FOIR Calculation
    foir = (existing_emi / monthly_income) * 100

    # Eligibility checks
    if monthly_income < 25000:
        reasons.append("Monthly income below minimum requirement")

    if foir > 50:
        reasons.append("FOIR exceeds allowed limit")

    if credit_score < 650:
        reasons.append("Low credit score")

    if age < 21 or age > 60:
        reasons.append("Age outside eligible range")

    if employment_type.lower() not in ["salaried", "self-employed"]:
        reasons.append("Invalid employment type")

    eligible = len(reasons) == 0

    return {
        "eligible": eligible,
        "foir": round(foir, 2),
        "credit_score": credit_score,
        "reasons": reasons if reasons else ["Eligible for loan"]
    }


