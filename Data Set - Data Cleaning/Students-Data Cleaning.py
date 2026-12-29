import pandas as pd
df=pd.read_csv(r"C:\Users\yamin\OneDrive\Tài liệu\AI-Engineering\Data Set - Data Cleaning\students_messy.csv")
df

df.info()
df.describe()

# Checking for duplicates and removing if any
df.duplicated().sum()
df=df.drop_duplicates().copy()
df

# Standardizing Values of 'name' and 'tutoring'
df["name"]=df["name"].str.strip().str.title()
df['tutoring'].value_counts()
df['tutoring']=df['tutoring'].replace({'Y':'Yes','N':'No'})

#Attendance percentage
df['attendance_pct'].describe()
df["attendance_pct"]=pd.to_numeric(df["attendance_pct"],errors="coerce")
df["attendance_pct"].isnull().sum()
invalid_attendance=(df["attendance_pct"]<0)|(df["attendance_pct"]>100)
print(df.loc[invalid_attendance, ["student_id","name","attendance_pct"]])
#Student_ID 1032 has 150.0 percentage
import numpy as np
df.loc[invalid_attendance,"attendance_pct"] = np.nan #Replacing with NaN
df["attendance_pct"]=df["attendance_pct"].fillna(df["attendance_pct"].median())

#Subject wise marks validation and cleaning
subjects = ["math","science","english"]
for col in subjects:
    df[col] = pd.to_numeric(df[col],errors="coerce")
    invalid_marks=(df[col] < 0) | (df[col]>100)
    df.loc[invalid_marks, col] = np.nan
#Checking null values and replacing it with median
df[subjects].isnull().sum()

for col in subjects:
    df[col]=df[col].fillna(df.groupby("grade")[col].transform("median"))
#Study Hours
df["study_hours_per_week"].info()
df["study_hours_per_week"].isnull().sum()
#168 hours per week
invalid_hours = ((df["study_hours_per_week"]<0) |(df["study_hours_per_week"]>168))
df.loc[invalid_hours,"study_hours_per_week"]=np.nan
#Filling with median
df["study_hours_per_week"]=df["study_hours_per_week"].fillna(df["study_hours_per_week"].median())

#As the marks with NaN is replaced with median let us recalculate the avg
df["average_recal"]=df[["math", "science", "english"]].mean(axis=1).round(1)

#Validation
df.isnull().sum() #No null
df.duplicated().sum() #No duplicates
df.info()

#Exporting the cleaned data to .csv file
df.to_csv("students_cleaned.csv", index=False)


