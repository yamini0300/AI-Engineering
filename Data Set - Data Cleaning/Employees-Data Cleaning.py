import pandas as pd
df=pd.read_csv(r"C:\Users\yamin\OneDrive\Tài liệu\AI-Engineering\Data Set - Data Cleaning\employees_messy.csv")
df

#Shape of the dataframe
print(df.shape) #Gives rows and columns
print(df.info()) #Information about the Column names, data types, and non-null counts
print(df.describe(include="all")) #Statistical summary of numerical and categorical columns

# 1.Check duplicates and remove if any
df.duplicated().sum()
df = df.drop_duplicates().copy() 
df

#2. Removing the unnecessary spaces
data_columns = ["name", "department","job_title", "city","remote"]
for col in data_columns:
    df[col] = df[col].astype("string").str.strip() #astype("string") converts values to Pandas nullable string type

#3. Standardising Data
df["job_title"].value_counts() #No changes needed
df["city"].value_counts() #No changes needed
df["department"].value_counts()
df["remote"].value_counts()

#Department
df["department"] = df["department"].str.title() #Converting the column names to title case
df["department"].unique()

#Remote
df['remote']=df["remote"].str.upper()
df['remote']=df["remote"].str.replace({"YES":'Yes','Y':'Yes','NO':'No','N':'No'})

#4. Cleaning invalid age & Rating
#Age
df["age"].describe()
df["age"] = pd.to_numeric(df["age"], errors="coerce") #Convert invalid values into NaN instead of raising an error
invalid_age = (df["age"] < 18) | (df["age"] > 60) #Reasonable working age
print(df.loc[invalid_age, ["employee_id", "name", "age"]])
#Employee_ID 192 and 144 are of age 230 and -5 respectively
import numpy as np
df.loc[invalid_age, "age"] = np.nan #Replacing with NaN
#Replacing NaN with Median value
median_age = df["age"].median()
df["age"] = df["age"].fillna(median_age)

#Rating
df["rating"].isnull().sum()
df["rating"] = df["rating"].fillna(df["rating"].median())



#5. Cleaning salary values
df["salary_usd"].describe()

df["salary_usd"] = (df["salary_usd"].astype("string").str.replace("$", "", regex=False).str.replace(",", "", regex=False).str.strip())
df["salary_usd"] = pd.to_numeric(df["salary_usd"], errors="coerce") 

print(df["salary_usd"].isnull().sum()) #Checking null values
median_salary = df["salary_usd"].median()
df["salary_usd"] = df["salary_usd"].fillna(median_salary)

#6. Missing city values
df["city"].isnull().sum()
#Filling it as 'Unknown'
df["city"] = df["city"].fillna("Unknown")

#7. Standardising Joining dates & Experienced years
df['join_date'].describe()
print(df["join_date"].isnull().sum()) #No null values
df["join_date"] = pd.to_datetime(df["join_date"],format="mixed",dayfirst=True,errors="coerce")

df['experience_years'].describe()
print(df["experience_years"].isnull().sum()) #No null values

# Validation
df.info()
df.isnull().sum() #No null values found
print(df.duplicated().sum()) #No duplicates found
print(df["department"].unique()) 
print(df["remote"].unique())

#Saving the cleaned .csv file
df.to_csv("employees_cleaned.csv", index=False)