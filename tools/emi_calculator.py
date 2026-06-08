@function_tool
def calculate_emi(principal: float, annual_rate: float, tenure_months: int) -> str:
    """Calculates the exact Monthly Installment (EMI) for a given loan amount, interest rate, and tenure."""
    # Strict mathematical calculation to prevent LLM hallucination
    r = (annual_rate / 12) / 100
    emi = principal * r * ((1 + r) ** tenure_months) / (((1 + r) ** tenure_months) - 1)
    return f"Calculated EMI: INR {round(emi, 2)} per month for {tenure_months} months."
