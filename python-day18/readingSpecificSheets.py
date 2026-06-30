import pandas as pd

df = pd.read_excel(
"HumanRes1.xlsx",
sheet_name="sheet3"
)

print(df.head())


