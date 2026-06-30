import pandas as pd

# Read CSV File
df = pd.read_csv("task1.csv")

# Display Data
print("Student Data:")
print(df)

# Display head()
print("Head:")
print(df.head())

# Display info()
print("Info:")
print(df.info())

# Display shape()
print("Shape:")
print(df.shape)