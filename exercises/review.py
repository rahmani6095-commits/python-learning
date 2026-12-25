import pandas as pd
df=pd.read_excel("exercises/department.xlsx")
print("basic table")
print(df)
print()
print(df.groupby("department")["salary"].mean())
print()
print(df.groupby("department")["employee"].count())
print()
print(df["employee"][df["salary"]==df["salary"].max()])
#%%
import pandas as pd
import numpy as np
df=pd.read_excel("freezer.xlsx")
print(df)
print()
print(df.isnull().sum().sum())
print()
df=df.dropna()
print(df)
print(df.duplicated().sum())
df=df.drop_duplicates()
print(df)
print(df.groupby("name")["price"].mean())
model_num=df.groupby("name")["model"].count()
print()
print(model_num.index)
print(model_num.values)

# %%
import pandas as pd 
import numpy as np
import matplotlib.pyplot as plt
df=pd.read_csv("store_sales.csv")
print(df.head(5))
print()
print(df.isnull().sum())
print()
print(df.duplicated().sum())
print()
df1=df.drop(columns="OrderID")
print(df1.duplicated().sum())
df1=df1.drop_duplicates()
print(df1.duplicated().sum())
print()
df1["Discount"]=df1["Discount"].fillna(0)
print(df1["Discount"])
df1["CustomerCity"]=df1["CustomerCity"].fillna("unknown")
print(df1["CustomerCity"])
print(df1.groupby("Category")["Price"].mean())
df3=df1.groupby("CustomerCity")["Quantity"].sum()
print(df3)
df2=df1.groupby("Category")["Price"].mean()
plt.figure(figsize=(8,4))
plt.bar(df2.index,df2.values,color=["orange","blue","red"])
plt.title("price mean for each category")
plt.xlabel("category")
plt.ylabel("price mean")
plt.show()
plt.figure(figsize=(8,4))
plt.plot(df3.index,df3.values,color="red",marker="o",ls="-",lw=2)
plt.title("sales qty for city")
plt.xlabel("city")
plt.ylabel("sales qty")
plt.grid(True)
plt.show()
# %%
class StoreAnalayzer:
    def __init__(self,data):
        self.data=data
    def cleaning(self):
        
    def analayze(self):


