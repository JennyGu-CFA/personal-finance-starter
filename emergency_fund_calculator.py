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


def recommended_months(income_risk, earners, expense_flexibility):
    months = 3

    if income_risk == "medium":
        months += 2
    elif income_risk == "high":
        months += 4

    if earners == "one":
        months += 2

    if expense_flexibility == "low":
        months += 2
    elif expense_flexibility == "medium":
        months += 1

    return min(months, 12)


def main():
    print("Emergency Fund Calculator")
    print("-------------------------")
    print("This educational tool estimates a household cash buffer.")
    print()

    monthly_expenses = ask_float("Monthly essential expenses: $")
    income_risk = ask_choice("Income risk (low/medium/high): ", ["low", "medium", "high"])
    earners = ask_choice("Number of earners (one/two): ", ["one", "two"])
    expense_flexibility = ask_choice(
        "Expense flexibility (low/medium/high): ", ["low", "medium", "high"]
    )

    months = recommended_months(income_risk, earners, expense_flexibility)
    target_cash = monthly_expenses * months

    print()
    print("Recommendation")
    print("--------------")
    print(f"Suggested emergency fund: {months:.0f} months")
    print(f"Target cash buffer: ${target_cash:,.2f}")
    print()
    print("Interpretation:")
    print("A larger buffer may be appropriate when income is unstable,")
    print("the household depends on one earner, or essential expenses are hard to reduce.")
    print()
    print("Education only. Not individualized financial advice.")


if __name__ == "__main__":
    main()
