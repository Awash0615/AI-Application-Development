hourly_wage = float(input("Enter hourly wage: "))
hours = float(input("Enter working hours: "))

def calculate_pay(hourly_wage, hours):
    return(hourly_wage * hours)


gross_pay = calculate_pay(hourly_wage, hours)

print(f"Your gross pay is {gross_pay:.2f}!")