import matplotlib.pyplot as plt
import pandas as pd

employees = pd.DataFrame({
    "Employee": ["A", "B", "C", "D", "E", "F"],
    "Department": ["HR", "IT", "HR", "Sales", "IT", "Sales"],
    "Salary": [35000, 60000, 42000, 50000, 65000, 48000]
})

# Department-wise Average Salary
dept_salary = employees.groupby("Department")["Salary"].mean()

plt.figure(figsize=(8,5))
plt.bar(dept_salary.index, dept_salary.values, color="purple")
plt.title("Department-wise Average Salary")
plt.xlabel("Department")
plt.ylabel("Average Salary")
plt.savefig("department_salary_bar.png")
plt.show()

# Salary Distribution Histogram
plt.figure(figsize=(8,5))
plt.hist(employees["Salary"], bins=5)
plt.title("Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Frequency")
plt.savefig("salary_distribution_histogram.png")
plt.show()

print("All charts have been saved as PNG images.")