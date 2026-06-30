import pandas as pd

df=pd.read_excel("student_marks.xlsx")

print("Students above 80 marks: ",df[df["Marks"]>80])

print("Students below 70 marks: ",df[df["Marks"]<70])

print("Topper: ",df.sort_values("Marks",ascending=False).head(1))