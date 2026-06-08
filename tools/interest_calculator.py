
# tools/interest_calculator.py

@function_tool
def calculate_simple_interest(principal, rate, time):
    """
    Simple Interest Calculation
    """

    simple_interest = (principal * rate * time) / 100

    return {
        "principal": principal,
        "rate": rate,
        "time_years": time,
        "simple_interest": round(simple_interest, 2),
        "total_amount": round(principal + simple_interest, 2)
    }

@function_tool
def calculate_compound_interest(principal, rate, time, compounds_per_year=1):
    """
    Compound Interest Calculation
    """

    amount = principal * (
        (1 + (rate / (100 * compounds_per_year)))
        ** (compounds_per_year * time)
    )

    compound_interest = amount - principal

    return {
        "principal": principal,
        "rate": rate,
        "time_years": time,
        "compound_interest": round(compound_interest, 2),
        "total_amount": round(amount, 2)
    }


