import pandas as pd

df=pd.read_csv("Internship_Selection_Dataset.csv")

print(df.head())
print(df[df["skills_score"]==10])
print(df.tail())
print(df.info())
print(df.columns)
print(df.shape)
print(df.describe()) 

print(df["certifications_count"].max())
print(df["backlogs"].min())
print(df[df["selected"]==1])
topTalents=df[(df["certifications_count"]>7) & (df["interview_score"]>7) & (df["skills_score"]>8)  & (df["CGPA"]>8) & (df["projects_count"]>=2) & (df["coding_test_score"]>7) & (df["linkedin_activity_score"]>6) & (df["github_score"]>9)]
print(topTalents)

print(df.groupby("selected")["CGPA"].min())