import pandas as pd
a = [1, 7, 2]
#Return the first value of the Series:
myvar = pd.Series(a, index = ["x", "y", "z"])
print(myvar)
#Return the value of "y":
print(myvar["y"])

#pandas series from a dictionary
calories = {"day1": 420, "day2": 380, "day3": 390}
#The keys of the dictionary become the labels.
myvar = pd.Series(calories)
print(myvar)

#Series using only data from "day1" and "day2":
myvar = pd.Series(calories, index = ["day1", "day2"])
print(myvar)