import pandas as pd

# Read Excel File
df = pd.read_excel("employee.xlsx")

# Find Average Salary
average_salary = df["Salary"].mean()

print("Average Salary:", average_salary)

# Export Results
result = pd.DataFrame({
    "Average Salary": [average_salary]
})

result.to_excel("employee_report1.xlsx", index=False)

print("employee_report1.xlsx created successfully!")