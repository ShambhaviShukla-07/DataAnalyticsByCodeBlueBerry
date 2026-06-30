import pandas as pd

data = {
"Name":["Rahul","Aman","Priya","Rohan","Neha"],
"Course":["Python","SQL","Python","Power BI","SQL"],
"Marks":[78,85,92,65,88]
}

df = pd.DataFrame(data)

print(df)

#filter students above 80 marks
print(df[df["Marks"]>80])
#df["Marks"]>80] returns True or False based on the condition
#df[df["Marks"]>80] returns the filtered df

print(df[df["Course"] == "SQL"])

#for multiple condition filtering - use & and |

#Conditional &
print(df[(df["Marks"] > 80)&(df["Course"]=="SQL")])
#Conditional |
print(df[(df["Course"] == "SQL")|(df["Course"]=="Python")])

print(df[(df["Marks"] >= 70)&(df["Marks"] <= 90)])

print("-----------")
#Shorthand for multiple condition for the same column is isin()
#isin() makes the code cleaner and is frequently used in real projects
print(df[df["Course"].isin(["Python","SQL"])])

#sorting data

#Sort in ascending order
print(df.sort_values("Marks"))

#Sort in descending order
print(df.sort_values("Marks",ascending=False))

#Find student with highest mark
print(df.sort_values("Marks",ascending=False).head(1))

data2={
    "Name":["A","B","C","D"],
    "Dept":["IT","IT","HR","HR"],
    "Salary":[50000,70000,45000,65000]
}
df1=pd.DataFrame(data2)

print(df1.sort_values(["Dept"]))     #sorts the df even if the column we are sorting on is in string
#Sorting multiple columns
print(df1.sort_values(["Dept","Salary"]))

