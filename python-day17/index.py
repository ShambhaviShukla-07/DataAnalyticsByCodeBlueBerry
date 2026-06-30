import pandas as pd

data={
    "Employee":["Rahul","Aman","Priya","Neha","Rohan"],
    "Dept":["IT","IT","HR","HR","Sales"],
    "Salary":[50000,60000,45000,55000,70000],
    "Gender":["M","M","F","F","M"]
}

df=pd.DataFrame(data)

#groupby - groups similar values together 
# no calculations yet...just grouping
print(df.groupby("Dept"))
print("-------")
#grouping data a/c to the employee count in each dept
print(df.groupby("Dept")["Employee"].count())
# Avg salary dept-wise (group dept-wise a/c to the avg salary)
print(df.groupby("Dept")["Salary"].mean())
#groupby sum of salary expense in each dept
print(df.groupby("Dept")["Salary"].sum())

print(df.groupby("Dept")["Salary"].max())

print(df.groupby("Dept")["Salary"].min())
print(df.groupby("Dept")["Salary"].agg(["count","sum","mean","max","min"]))
print(df.groupby(["Dept","G`ender"])["Salary"].mean())

result=df.groupby("Dept")["Salary"].mean()
print("************")
print(result.reset_index())   #converts back into 

#value_counts() == groupby().size()
print(df["Dept"].value_counts())
print(df.groupby("Dept").size())