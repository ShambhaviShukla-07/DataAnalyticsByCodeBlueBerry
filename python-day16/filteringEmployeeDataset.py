import pandas as pd

empData={
    "Name":["Kanika","Kriti","Madhu","Kritika"],
    "EmpID":[55,34,21,57],
    "Salary":[40000,70000,60000,65000],
    "Dept":["IT","HR","R&D","HR"]
}

df=pd.DataFrame(empData)

print("Details of employees earning above 50000",df[df["Salary"]>50000])

print(df[df["Dept"]=="HR"])

print("Employee with highest salary: ",df.sort_values("Salary",ascending=False).head(1))

df1=df.sort_values("Salary",ascending=False)
print(df1)

print(df1.head(3))