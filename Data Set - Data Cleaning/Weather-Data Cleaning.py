import pandas as pd
df=pd.read_csv(r"C:\Users\yamin\OneDrive\Tài liệu\AI-Engineering\Data Set - Data Cleaning\weather_messy.csv")
df
df.head()

df.info()
#Note: date is str
df.columns
#Dropping duplicates
df.duplicated().sum()
df=df.drop_duplicates().copy()
df

#Standardization
df['city'].value_counts()
df['city']=(df['city'].str.strip().str.title())

df['condition'].value_counts()
df['condition']=(df['condition'].str.strip().str.title())

#Converting date dtype to float
df['date'].isnull().sum() #No Null
df['date']=pd.to_datetime(df['date'],format='mixed',dayfirst=True,errors='coerce')

#Checking for null values
df.isnull().sum() #humidity-12, rainfall-12
invalid_humidity=df['humidity_pct']>=100
print(df.loc[invalid_humidity]) #Reading_Id 45 has 180 
#Replacing 180 with NaN
import numpy as np
df["humidity_pct"]=df["humidity_pct"].replace(180,np.nan)
#Filling it with median
df["humidity_pct"]=df["humidity_pct"].fillna(df['humidity_pct'].median())

print(df[df['rainfall_mm'].isnull()])
df['rainfall_mm'].median() #As the median is 0.0, let's calculate the rainfall_mm based on the condition

#median calculation for the rainy days
rainy_median=df[df["condition"]=="Rainy"]["rainfall_mm"].median()
#Filled with rainy median value
df.loc[(df["condition"]=="Rainy")&(df["rainfall_mm"].isnull()),"rainfall_mm"]=rainy_median
#Filling other rainfall_mm with 0 i.e.,median value
df["rainfall_mm"]=df["rainfall_mm"].fillna(0)

#Checking invalid temperature
invalid_temp=(df['max_temp_c']<df['min_temp_c'])|(df['max_temp_c']>100)|(df['max_temp_c']<=0)
df.loc[invalid_temp] #Reading ID - 86 has -99 as max temp

#Replacing max_temp_c with NaN
df['max_temp_c']=df['max_temp_c'].replace([-99,999],np.nan)

#Saving the cleaned data
df.to_csv("weather_cleaned.csv",index=False)

print("Data cleaning is done")