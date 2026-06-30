import pandas as pd
import numpy as np

data={
    "Name":[" Ritika   ","    Ayush  ","  Madhavi  ",None,"Adi"],
    "Age":[20, 30,24, np.nan,23],
    "Course":["DA","DS"," MERN ", "DA","ds"],
    "City":[" Delhi","delhi","DELHI","Lucknow","LUCKNOW"]
}

df=pd.DataFrame(data)

print(df)

print("---------------------" )

# dropna removes all rows with missing values in the new dataframe 
# for changing original dataframe by removing missing or null values use dropna(inplace=Ture) 

print(df.isnull())        #gives True in place of the value if it is missing(NaN / None) and False if the value is available
print("---------------------" )
print(df.isnull().sum())  # gives the count of number of missing values in a column
print("---------------------" )
new_df=df.dropna()        #removes rows with missing values
print(new_df)
print("---------------------" )
print(df)

print("---------------------" )

new_d=df.dropna(inplace=True) #removes rows with missing values from the original dataframe and returns 'none'...before returning 'none', df is updated with NaN rows removed
print(new_d)    # new_d is none
print("---------------------" )
print(df)       # updated df is the value after removal of rows with NaN
print("---------------------" )

#Instead of deleting rows with missing values, if you just want to replace them, then use fillna()
print(df["Age"].fillna(0))     # works on specific column and gives output as a column adter replacing the NaN value
print("---------------------" )
new_df=df["Age"].fillna(df["Age"].mean())  # because 0 is a fake data, it is better to use mean() with fillna() to fill missing values
print(new_df)
print("---------------------" )

#Finding duplicate records
print(df.duplicated())   #returns True if finds more than one duplicate values.....returns True for the values that have occured more than once, but false for its first occurance 
# example - if there are three Ram in df, it the place of first Ram, it will return False, but in place of 2nd and 3rd Ram it will return True

print(df.duplicated().sum())  #returns the count of number of values that are duplicated....returns 1 if only Ram is duplicated

newD=df.drop_duplicates();
print(newD) #removes rows with duplicated values in the original df and returns the new df 
# for changing original dataframe by removing duplicate values use df.drop_duplicates(inplace=True)

newDup=df.drop_duplicates(inplace=True) #removes rows with duplicate values from the original dataframe and returns 'none'...before returning 'none', df is updated with duplicate rows removed
print(new_d)    # newDup is none
print("---------------------" )
print(df)       # updated df is the value after removal of rows with duplicate values

#Renaming columns   -   Renames a specific column name and stores it inside another df....original df still remains the same
renamed_df=df.rename(
    columns={
        "Name":"StudentName"      #Changes the name of the column from "Name" to "StudentName"
    }
)

print(renamed_df)      # StudentName,Age,Course
print("----------")
print(df)              # Name,Age,Course

#Cleaning Text Data

#Dataset - Delhi , DELHI , delhi

#Converting to upper case
df["City"]=df["City"].str.upper()
print(df)                     #Changes the original df
#Converting to lower case
df["City"]=df["City"].str.lower()
print(df)                     #Changes the original df

#Removing extra spaces
df["Name"]=df["Name"].str.strip()
print(df)


data2={
     "Name":[" Ritika   ","    Ayush  ","  Madhavi  ",None,"Adi"],
     "Gender":["Female","Male","F","M","M"],
    "Age":["20", "30","24", "21","23"],
    "Course":["DA","DS"," MERN ", "DA","ds"],
    "City":[" Delhi","delhi","DELHI","Lucknow","LUCKNOW"]
}
df1=pd.DataFrame(data2)
# np.nan is not string value 
#Changing data type of a column
print(df1.dtypes)       #Currenly everything is in string
df1["Age"]=df1["Age"].astype(int)    # to convert to integer
# df1["Age"] = df1["Age"].astype(float) # to convert to float

print(df1.dtypes)       #To know the data type of every column in a df

# Replacing any value in a column - does not change the original df, you have to assign the change to another df
newD=df1.replace("M","Male")
NewD=newD.replace("F","Female")
print(df1)
print(NewD)
