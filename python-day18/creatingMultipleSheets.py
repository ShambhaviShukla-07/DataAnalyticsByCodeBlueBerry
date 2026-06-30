import pandas as pd

with pd.ExcelWriter("report.xlsx") as writer:
    students_df.to_excel(
        writer,
        sheet_name="Students",
        index=False
    )

    marks_df.to_excel(
        writer,
        sheet_name="Marks",
        index=False
    )


