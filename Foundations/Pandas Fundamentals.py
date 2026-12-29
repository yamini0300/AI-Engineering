import numpy as np #Importing numpy library
from numpy import random #Importing random module from numpy library
import pandas as pd #Importing pandas library

#Creating a pandas Series
s1=pd.Series([10,20,30,40,50],index=["1","2","3","4","5"])#Indexing the series with custom index values
print(s1)

#Creating a pandas DataFrame
df1=pd.DataFrame(data={"English":[60,95,70,85,90],"Maths":[80,75,90,95,85],"Science":[70,80,75,90,95]})
print(df1)

#Creating a dummy data for a bakery
np.random.seed(0) #Setting seed for reproducibility, without it the random numbers will change every time you run the code
Products=["Bread","Cake","Pastry","Cookies","Muffins"]
dummy_data=pd.DataFrame(data={"Customer_ID":random.choice(range(11),size=10, replace=False), #Generating 10 unique random customer IDs from 0 to 10
                              "Products":random.choice(Products,size=10), #Choice is used to randomly select products from the Products list
                              "Quantity":random.randint(1,5,10)})
print(dummy_data)

print(dummy_data.T)


#Importing data from a CSV file
df=pd.read_csv(r"C:\Users\yamin\OneDrive\Tài liệu\AI-Engineering\Data Set - Data Cleaning\employees_messy.csv",sep=",") #Reading data from a CSV file named 'employees_messy.csv' located in the specified path
print(df) #Printing the DataFrame to see the imported data

#To extract the specified number of rows.
df=pd.read_csv(r"C:\Users\yamin\OneDrive\Tài liệu\AI-Engineering\Data Set - Data Cleaning\employees_messy.csv",nrows=10) #Reading only the first 10 rows of the CSV file
print(df)

#Selecting a specific column from the DataFrame
df=pd.read_csv(r"C:\Users\yamin\OneDrive\Tài liệu\AI-Engineering\Data Set - Data Cleaning\employees_messy.csv",usecols=["city","salary_usd"]) #Reading only the 'city' and 'salary_usd' columns from the CSV file
print(df)

#To print the first five rows of the DataFrame
df=pd.read_csv(r"C:\Users\yamin\OneDrive\Tài liệu\AI-Engineering\Data Set - Data Cleaning\employees_messy.csv") #Reading the entire CSV file
print(df.head()) #Printing the first five rows of the DataFrame
print(df.head(20)) #Printing the first 20 rows of the DataFrame

#To print the last five rows of the DataFrame
df=pd.read_csv(r"C:\Users\yamin\OneDrive\Tài liệu\AI-Engineering\Data Set - Data Cleaning\employees_messy.csv") #Reading the entire CSV file
print(df.tail()) 

#Fetching the basic information about the DataFrame
print(df.info()) #Printing the basic information about the DataFrame, including the number of non-null entries, data types of each column, and memory usage

#Columns of the DataFrame
print(df.columns) #Printing the column names of the DataFrame

#Statistical summary of the DataFrame
print(df.describe()) #Printing the statistical summary of the DataFrame, including count, mean, standard deviation, minimum, maximum, and quartile values for each numerical column

print(df.describe(include="object")) #Printing the statistical summary of the DataFrame for object columns

