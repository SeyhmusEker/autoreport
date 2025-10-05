import requests 
import pandas as pd


url="https://jsonplaceholder.typicode.com/users"

response = requests.get(url) #get information from url

data=response.json() #convert to json format

df=pd.DataFrame(data) #convert to dataframe

print(df.head) #print first 5 rows of dataframe

df=df.drop(columns=['address','company']) #drop address and company columns

output_path="user_reports.xlsx"
df.to_excel(output_path ,index=False) #save dataframe to excel file

print(f"Data saved to {output_path}")