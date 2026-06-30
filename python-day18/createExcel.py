import pandas as pd

data = {
"Name":["Rahul","Aman"],
"Marks":[78,85]
}
df = pd.DataFrame(data)

df.to_excel("output.xlsx",index=False)