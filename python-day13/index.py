import pandas as pd

#to read excel file - pip install openpyxl

#Read data from excel
df=pd.read_excel("marks_data.xlsx")
print(df)

print(df.head())     #shows first five rows
print(df.tail())     #shows last 5 rows

print(df.info())     #gives details of dataframe  - no of rows, no of columns, data types, missing values
print(df.columns)   #gives column name
print(df.shape)    #gives total number of rows and columns
print(df[["Name","Marks"]])   #access multiple columns
print(df["Age"])     #access single column

print(df["Marks"].max())
print(df["Marks"].min())
print(df["Marks"].sum())
print(df["Marks"].mean)

print(df.describe())  #tells all differenct calculation(aggregate functions) of data like count, std etc....works only on numeric value column of the table
print(df[df["Marks"]>80])
print(df[df["Course"]=="Python"])

print(df[(df["Marks"]>80) & (df["Course"]=="Python")])

print(df.sort_values("Marks",ascending=False))
print(df.sort_values("Marks",ascending=True))


#topper number
topper=df[df["Marks"]==df["Marks"].max()]
print(topper)

#Group By
print(df.groupby("Course")["Marks"].mean())   #same courses ko group kr diya hai unke mean k according
print(df.groupby("Course")["Marks"].max())   #same courses ko group kr diya hai unke max k according
#Read from CSV file
