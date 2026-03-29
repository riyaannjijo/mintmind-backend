def calculate_emergency_fund(savings, expenses):
    months = savings / expenses if expenses else 0

    if months < 1:
        return 0
    elif months < 3:
        return 10
    elif months < 6:
        return 15
    else:
        return 20


def calculate_debt_score(debt, income):
    dti = debt / income if income else 0

    if dti > 0.5:
        return 0
    elif dti > 0.3:
        return 5
    elif dti > 0.1:
        return 10
    else:
        return 15


def calculate_score(data):
    ef = calculate_emergency_fund(data.savings, data.expenses)
    debt = calculate_debt_score(data.debt, data.income)

    insurance = 10 if data.insurance > 0 else 0
    investments = 10 if data.investments > 0 else 0
    tax = 8
    retirement = 10

    total = ef + debt + insurance + investments + tax + retirement

    return {
        "score": total,
        "breakdown": {
            "emergency": ef,
            "debt": debt,
            "insurance": insurance,
            "investments": investments,
            "tax": tax,
            "retirement": retirement,
        }
    }


def fire_calculator(age, retirement_age, monthly_expense, return_rate=0.12):
    years = retirement_age - age
    annual_expense = monthly_expense * 12

    corpus = annual_expense * 25  # 4% rule

    monthly_rate = return_rate / 12
    months = years * 12

    sip = corpus * monthly_rate / ((1 + monthly_rate)**months - 1)

    return {
        "target_corpus": corpus,
        "monthly_sip": sip
    }