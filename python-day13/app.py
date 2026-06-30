import pandas as pd

#Series - 1 dimension (single column)
marks=pd.Series([
    78,97,98,90,45
])
print(marks)
print(marks[0])

students=pd.Series([
    "Rahul",
    "Priya",
    "Aman"
])
print(students)

#DATAFRAME - 2 Dimension (multiple columns)

data={
    "Name":["Ritika","Ayush","Madhavi"],
    "Age":[20,30,24],
    "Course":["DA","DS","MERN"]
}
df=pd.DataFrame(data)
print(df)