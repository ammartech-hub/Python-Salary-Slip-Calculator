print("SALARY SLIP CALCULATOR")

# Take input from the employee
emp_name = input("Enter the employee name: ")
sal = float(input("Enter the salary: "))
bou_amunt = float(input("Enter the Bonus Amount: "))
tax_per = float(input("Enter the Tax Percentage: "))

# Calculate Gross Salary
total_salary = sal + bou_amunt

# Calculate Tax Amount
tax = (total_salary * tax_per) / 100

# Calculate Net Salary
net_salary = total_salary - tax

# Display Employee Salary Slip
print("\n========== SALARY SLIP ==========")

print("Employee Name:", emp_name)
print("Basic Salary:", sal)
print("Bonus Amount:", bou_amunt)
print("Gross Salary:", total_salary)
print("Tax Percentage:", tax_per, "%")
print("Tax Amount:", tax)
print("Net Salary:", net_salary)

print("=================================")