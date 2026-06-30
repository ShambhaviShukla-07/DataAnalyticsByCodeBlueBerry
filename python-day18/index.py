import pandas as pd

#read only names and marks
df=pd.read_csv("data.csv",usecols=["Name","Marks"])
print(df)

#read limited rows (n rows)
df1=pd.read_csv("data.csv",nrows=3)
print(df1)

df2=pd.read_csv("data.csv")
print(df.head(3))