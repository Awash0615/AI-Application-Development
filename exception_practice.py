try:
    hourly_wage = float(input("Enter hourly wage: "))
    print(f"Hourly wage is, {hourly_wage:.2f}")
except ValueError:
    print("Invalid input! Please input a number")