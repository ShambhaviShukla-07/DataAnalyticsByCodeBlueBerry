import pandas as pd

data = {
"Employee":["A","B","C"],
"Salary":[50000,60000,70000]
}

df=pd.DataFrame(data)

avg=[df["Salary"].mean()]

avgData={
    "Calculation":["Average Salary"]
}
avg_df = pd.DataFrame(df["Salary"].mean())


avg_df.to_excel(
"employee_report.xlsx",
index=False)