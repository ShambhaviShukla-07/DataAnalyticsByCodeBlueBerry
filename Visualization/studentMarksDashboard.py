import matplotlib.pyplot as plt
import pandas as pd


students = ["Rahul", "Aman", "Priya", "Neha", "Rohan", "Kiran"]
marks = [78, 85, 92, 88, 75, 81]

# Bar Chart
plt.figure(figsize=(8,5))
plt.bar(students, marks, color="orange")
plt.title("Student Marks")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.savefig("student_marks_bar.png")
plt.show()

# Histogram
plt.figure(figsize=(8,5))
plt.hist(marks, bins=5)
plt.title("Marks Distribution")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.savefig("student_marks_histogram.png")
plt.show()
