import matplotlib.pyplot as plt
import pandas as pd

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
sales = [50000, 62000, 70000, 65000, 80000, 90000]

# Line Chart
plt.figure(figsize=(8,5))
plt.plot(months, sales, marker="x", color="blue")
plt.title("Monthly Sales Line Chart")
plt.xlabel("Months")
plt.ylabel("Sales")
plt.grid(True)
plt.savefig("monthly_sales_line.png")
plt.show()

# Bar Chart
plt.figure(figsize=(8,5))
plt.bar(months, sales, color="green")
plt.title("Monthly Sales Bar Chart")
plt.xlabel("Months")
plt.ylabel("Sales")
plt.savefig("monthly_sales_bar.png")
plt.show()

# Pie Chart
plt.figure(figsize=(6,6))
plt.pie(sales, labels=months, autopct="%1.1f%%", startangle=90)
plt.title("Monthly Sales Distribution")
plt.savefig("monthly_sales_pie.png")
plt.show()
