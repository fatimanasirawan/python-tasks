try:
    income = float(input("Enter your annual income: "))

    # Check whether income is negative
    if income < 0:
        print("Error: Income cannot be negative.")

    else:
        # Calculate tax according to income brackets

        if income <= 15000:
            tax = 0

        elif income <= 40000:
            tax = (income - 15000) * 0.20

        elif income <= 100000:
            tax = (25000 * 0.20) + (income - 40000) * 0.35

        else:
            tax = (25000 * 0.20) + (60000 * 0.35) + (income - 100000) * 0.45

        # Calculate effective tax rate
        if income == 0:
            effective_rate = 0
        else:
            effective_rate = (tax / income) * 100

        # Display results
        print("Total tax owed:", round(tax, 2))
        print("Effective tax rate:", round(effective_rate, 2), "%")

except ValueError:
    print("Error: Please enter a valid numeric income.")
