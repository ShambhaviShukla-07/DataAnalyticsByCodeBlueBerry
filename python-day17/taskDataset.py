import pandas as pd

df = pd.read_csv("student-lifestyle-and-stress-dataset.csv")

# Display Dataset
print(df)

# Detect Missing Values
print(df.isnull().sum())

# Count Missing Values
print(df.isnull().sum().sum())

# Remove Missing Values
print(df.dropna())

# Permanently Remove Missing Values
df.dropna(inplace=True)

# Fill Missing Values with 0
print(df.fillna(0))

# Fill Missing Values with Mean
print(df.fillna(df.mean(numeric_only=True)))

# Finding Duplicate Records
print(df.duplicated())

# Count Duplicate Records
print(df.duplicated().sum())

# Remove Duplicate Records
print(df.drop_duplicates())

# Permanently Remove Duplicate Records
df.drop_duplicates(inplace=True)

# Rename Column
print(df.rename(columns={"Study_Hours": "StudyHrs"}))

# Check Data Types
print(df.dtypes)

# Convert Data Type
df["Month"] = df["Month"].astype(int)
df["Attendance"] = df["Attendance"].astype(float)

# Replace Values
df["Student_Type"] = df["Student_Type"].replace({
    "school": "School",
    "college": "College"
})

# Filtering Data

# Attendance above 80
df_filtered = df[df["Attendance"] > 80]
print(df_filtered)

# Study Hours between 4 and 8
df_filtered = df[(df["Study_Hours"] >= 4) & (df["Study_Hours"] <= 8)]
print(df_filtered)

# Equal To Condition
print(df[df["Student_Type"] == "College"])

# Not Equal To Condition
print(df[df["Student_Type"] != "College"])

# Multiple Conditions (AND)
print(df[(df["Student_Type"] == "College") &
         (df["Stress_Level"] == 1)])

# Multiple Conditions (OR)
print(df[(df["Student_Type"] == "College") |
         (df["Stress_Level"] == 1)])

# Between Range Filtering
print(df[df["Sleep_Hours"].between(5, 8)])

# Using isin()
print(df[df["Student_Type"].isin(["College", "School"])])

# Filter Top Records
print(df[df["Study_Hours"] > 8])

# Sorting Data (Ascending)
print(df.sort_values("Study_Hours"))

# Sorting Data (Descending)
print(df.sort_values("Study_Hours", ascending=False))

# Highest Study Hours
print(df.sort_values("Study_Hours", ascending=False).head(1))

# Top 3 Highest Study Hours
print(df.sort_values("Study_Hours", ascending=False).head(3))

# Sorting Multiple Columns
print(df.sort_values(["Study_Hours", "Attendance"]))

# GroupBy and Aggregations

# Group By Student Type
print(df.groupby("Student_Type"))

# Count Records Student Type Wise
print(df.groupby("Student_Type")["Stress_Level"].count())

# Average Study Hours Student Type Wise
print(df.groupby("Student_Type")["Study_Hours"].mean())

# Average Sleep Hours Student Type Wise
print(df.groupby("Student_Type")["Sleep_Hours"].mean())

# Maximum Attendance Student Type Wise
print(df.groupby("Student_Type")["Attendance"].max())

# Minimum Attendance Student Type Wise
print(df.groupby("Student_Type")["Attendance"].min())

# Multiple Aggregations
print(
    df.groupby("Student_Type")["Attendance"]
      .agg(['sum', 'mean', 'max', 'min'])
)