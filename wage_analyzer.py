h_wage = float(input("Enter your hourly wage: "))
h_hours = float(input("Enter your working hours per week: "))

def calculate_pay(h_wage,h_hours):
    return h_wage*h_hours

print(f"Gross pay is: ${calculate_pay(h_wage,h_hours):.2f}")

if h_wage < 17:
    print("Your hourly wage is below target wage")
elif 17 <= h_wage <= 19.99:
    print("Your hourly wage is entry level wage")
elif 20 <= h_wage <= 24.99:
    print("Your hourly wage is competitive wage")
elif h_wage >= 25:
    print("Your hourly wage is higher wage")

def check_overtime(h_hours,threshold=44):
    return h_hours > threshold

if check_overtime(h_hours):
    print("You are working overtime!")
else:
    print("No overtime for you!")
