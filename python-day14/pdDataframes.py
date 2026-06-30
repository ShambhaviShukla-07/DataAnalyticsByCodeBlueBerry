import pandas as pd

data = {
  "calories": [420, 380, 390],
  "duration": [50, 40, 45]
}
#load data into a DataFrame object:
df = pd.DataFrame(data)
print(df) 

#refer to the row index:
#returns the specified row only
print(df.loc[0])
print(df.loc[2])  # will be printed as series

#use a list of indexes:
#returns multiple specified rows
print(df.loc[[0, 2]])

#Add a list of names to give each row a name:
#gives label to each row
data = {
  "calories": [420, 380, 390],
  "duration": [50, 40, 45]
}
df = pd.DataFrame(data, index = ["day1", "day2", "day3"])
print(df) 
#refer to the named index:
print(df.loc["day2"])

#to read a csv file
df = pd.read_csv('student.csv')
print(df) 
#use to_string() to print the entire DataFrame.
print(df.to_string()) 

#You can check your system's maximum rows with the pd.options.display.max_rows statement.
print(pd.options.display.max_rows) 
#In my system the number is 60, which means that if the DataFrame contains more than 60 rows, the print(df) statement will return only the headers and the first and last 5 rows.
#You can change the maximum rows number with the same statement.
pd.options.display.max_rows = 9999
df = pd.read_csv('Internship_Selection_Dataset.csv')
print(df) 

