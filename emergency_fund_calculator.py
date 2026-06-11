def ask_float(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value < 0:
                print("Please enter a non-negative number.")
                continue
            return value
        except ValueError:
            print("Please enter a number.")


def ask_choice(prompt, choices):
    normalized = {choice.lower(): choice for choice in choices}
    while True:
        answer = input(prompt).strip().lower()
        if answer in normalized:
            return normalized[answer]
        print(f"Please choose one of: {', '.join(choices)}")


def lifecycle_adjustment(stage):
    adjustments = {
        "student": -1,
        "early": 0,
        "family": 2,
        "midcareer": 1,
        "pre-retirement": 3,
        "retired": 4,
    }
    return adjustments[stage]


def risk_adjustment(income_risk, earners, replacement_speed, expense_flexibility):
    months = 0

    if income_risk == "medium":
        months += 2
    elif income_risk == "high":
        months += 4

    if earners == "one":
        months += 2

    if replacement_speed == "slow":
        months += 2
    elif replacement_speed == "medium":
        months += 1

    if expense_flexibility == "low":
        months += 2
    elif expense_flexibility == "medium":
        months += 1

    return months


def debt_pressure_adjustment(credit_card_balance, monthly_income):
    if monthly_income == 0:
        return 2
    card_to_income = credit_card_balance / monthly_income
    if card_to_income >= 1:
        return 2
    if card_to_income >= 0.5:
        return 1
    return 0


def scenario_months(base_months):
    return {
        "baseline": max(1, base_months - 2),
        "stress": base_months,
        "severe": min(18, base_months + 3),
    }


def liquidity_buckets(stress_target, monthly_obligations):
    operating = min(stress_target, monthly_obligations)
    remaining = max(0, stress_target - operating)
    near_term = min(remaining, monthly_obligations * 2)
    extended = max(0, remaining - near_term)
    return operating, near_term, extended


def print_money_market_guidance(operating, near_term, extended, credit_card_balance):
    print("Suggested liquidity design")
    print("--------------------------")
    print(f"1. Operating checking account: ${operating:,.2f}")
    print("   Use this for bills due in the next 30 days.")
    print()
    print(f"2. Insured high-yield savings or money market deposit account: ${near_term:,.2f}")
    print("   Use this for the next 1-2 months of obligations.")
    print()
    print(f"3. Treasury-only money market fund or short T-bill ladder: ${extended:,.2f}")
    print("   Use this for the extended reserve that does not need same-day access.")
    print()

    if credit_card_balance > 0:
        print("Debt warning:")
        print("If credit card debt is revolving at a high interest rate, paying it down")
        print("usually beats holding excess low-yield cash beyond the immediate bill buffer.")
        print()

    print("Simple household operating rule:")
    print("- Keep one month of bills in checking.")
    print("- Automate monthly transfers to the reserve account after each paycheck.")
    print("- Review the target after job changes, a new mortgage, a child, or retirement.")
    print("- Do not use stock funds for emergency money needed within the next year.")
    print()


def main():
    print("Household Finance OS")
    print("--------------------")
    print("Module 1: Household Liquidity Optimizer")
    print("A scenario-based alternative to the generic 3-6 month rule.")
    print()

    monthly_income = ask_float("Monthly after-tax household income: $")
    living_expenses = ask_float("Monthly essential living expenses, excluding debt payments: $")
    mortgage_or_rent = ask_float("Monthly mortgage or rent payment: $")
    car_loan = ask_float("Monthly car loan payment: $")
    student_or_other_loans = ask_float("Monthly student loan or other required loan payments: $")
    credit_card_minimum = ask_float("Monthly credit card minimum payment: $")
    credit_card_balance = ask_float("Current credit card balance: $")

    print()
    lifecycle_stage = ask_choice(
        "Lifecycle stage (student/early/family/midcareer/pre-retirement/retired): ",
        ["student", "early", "family", "midcareer", "pre-retirement", "retired"],
    )
    income_risk = ask_choice("Income risk (low/medium/high): ", ["low", "medium", "high"])
    earners = ask_choice("Number of earners (one/two): ", ["one", "two"])
    replacement_speed = ask_choice(
        "How quickly could income be replaced? (fast/medium/slow): ",
        ["fast", "medium", "slow"],
    )
    expense_flexibility = ask_choice(
        "Expense flexibility (low/medium/high): ", ["low", "medium", "high"]
    )

    monthly_obligations = (
        living_expenses
        + mortgage_or_rent
        + car_loan
        + student_or_other_loans
        + credit_card_minimum
    )

    base_months = 3
    base_months += lifecycle_adjustment(lifecycle_stage)
    base_months += risk_adjustment(income_risk, earners, replacement_speed, expense_flexibility)
    base_months += debt_pressure_adjustment(credit_card_balance, monthly_income)
    base_months = max(1, min(base_months, 15))

    scenarios = scenario_months(base_months)

    print()
    print("Scenario analysis")
    print("-----------------")
    for name, months in scenarios.items():
        target = monthly_obligations * months
        print(f"{name.title():8} | {months:2.0f} months | ${target:,.2f}")

    stress_target = monthly_obligations * scenarios["stress"]
    operating, near_term, extended = liquidity_buckets(stress_target, monthly_obligations)

    print()
    print_money_market_guidance(operating, near_term, extended, credit_card_balance)
    print("Education only. Not individualized investment, tax, or legal advice.")


if __name__ == "__main__":
    main()
