import pandas as pd
df=pd.read_csv(r"C:\Users\yamin\OneDrive\Tài liệu\AI-Engineering\Data Set - Data Cleaning\orders_messy.csv")
df

df.info()
df.describe()

# Check duplicates and remove if any
df.duplicated().sum()#5 duplicates found
df=df.drop_duplicates().copy() 
df
#Standardization
df['product'].value_counts() #No discrepancies
df['payment_method'].value_counts()#No discrepancies

# Standardizing 'status', 'category' and 'payment'
df['status'].value_counts()
df['status']=df['status'].str.title().str.strip() #Status is standardized

df['category'].value_counts()
df['category']=df['category'].str.title().str.strip() #Categories are standardized

#Checking for null values and filling it with 'Unknown'
df["payment_method"].value_counts()
df["payment_method"].isnull().sum()#10 
df["payment_method"]=df["payment_method"].fillna("Unknown")

#Cleaning 
df['order_date'].describe()
print(df["order_date"].isnull().sum()) #No null values
#Converting into date format
df["order_date"]=pd.to_datetime(df["order_date"],format="mixed",dayfirst=True,errors="coerce")

df['total'].info()#dtype is string and no null values
df['total']=df['total'].astype(str).replace("$","",regex=False)
#Converting str to float
df['total']=pd.to_numeric(df['total'],errors='coerce')
df

print(df[df['quantity']<=0])#order_id 5083 has -2 and total paid is 73.79, so the expected quantity is 1.
print(df[df['quantity']>100])#order_id 5077 has 500 and total paid is 651.56, so the expected quantity is 5.

#Correcting the quantities
df.loc[df["order_id"]==5077,"quantity"]=5
df.loc[df["order_id"]==5083,"quantity"]=1


print(df[["total","discount_pct"]].isnull().sum()) #discount - 10, total - 18
#Calculating discount percentage and filling it
df["discount_pct"]=df["discount_pct"].fillna((1-df["total"]/(df["quantity"]*df["unit_price"])) * 100)
df["discount_pct"]=df["discount_pct"].round(0)

#Calculating total and filling them with the values
df["total"]=df["total"].fillna(df["quantity"]*df["unit_price"]*(1-df["discount_pct"]/100))
df["total"]=df["total"].round(2)

#Order_ID-5020 has null in both total and discount
df.loc[df["order_id"]==5020,"discount_pct"]=0
df.loc[df["order_id"]==5020,"total"]=df['quantity']*df['unit_price']


#saving the cleaned data to .csv file
df.to_csv("orders_cleaned.csv",index=False)





