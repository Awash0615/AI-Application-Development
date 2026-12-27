employees = []
num = int(input("Enter number of employees: "))

for i in range(1, num+1):
    employees.append(input(f"Enter employee {i}'s name: "))

for employee in employees:
    print(employee)

print(f"Total number of employees entered: {len(employees)}")
