#Employee profile#
e_name = input("Enter employee's name: ")
e_HWage = float(input("Enter employee's hourly wage: "))
e_Working_hours = float(input("Enter employee's working hours: "))
is_Currently_employed = input("Is the employee currently employed? (yes/no): ").strip().lower() == "yes"
Gross_pay = e_HWage * e_Working_hours

print(f"Employee Name: {e_name} has an hourly wage of ${e_HWage} and works {e_Working_hours} hours per week.")
print(f"It is {is_Currently_employed} that they are currently employed, and their gross pay is ${Gross_pay}.")