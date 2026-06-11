import pandas as pd 
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

#import csv file...
df = pd.read_csv("Diwali Sales Data.csv", encoding= "unicode_escape")
print(df.shape)
print(df.head)
print(df.info)

#drop null column...
print(df.columns)
df.drop(["Status","unnamed1"], axis=1, inplace=True)
print(pd.isnull(df).sum())

#drop null values...
df.dropna(inplace=True)
print(pd.isnull(df).sum())
print(df.shape)

#change data type
df["Amount"] = df["Amount"].astype("int")
print(df["Amount"].dtypes)

#rename column
df.rename(columns= {"Marital_Status":"M_Status"})
print(df.columns)

#describe method
print(df.describe())
print(df[["Age","Orders","Amount"]].describe())


#EDA

#gender count

ax = sns.countplot(x = "Gender", data = df)
for bars in ax.containers:
    ax.bar_label(bars)
plt.show()

#Chart for gender wise total spend

sales_gen = df.groupby(["Gender"], as_index=False)["Amount"].sum().sort_values(by="Amount",ascending=False)
sns.barplot(x = "Gender" , y = "Amount" , data = sales_gen)
plt.show()
print(sales_gen)

# group by age

bx = sns.countplot(data = df, x = "Age Group", hue = "Gender")
for bars in bx.containers:
    bx.bar_label(bars)
plt.show()


# Chart for age wise spend

sales_age = df.groupby(["Age Group"], as_index=False)["Amount"].sum().sort_values(by="Amount",ascending=False)
sns.barplot(x = "Age Group" , y = "Amount" , data = sales_age)
plt.show()

#state wise orders

sales_state = df.groupby(["State"],as_index=False)["Orders"].sum().sort_values(by= "Orders", ascending=False).head(10)
sns.set(rc={"figure.figsize":(15,5)}) 
sns.barplot(data = sales_state, x= "State", y= "Orders")
plt.show()

# state wise spend

sales_state = df.groupby(["State"],as_index=False)["Amount"].sum().sort_values(by= "Amount", ascending=False).head(10)
sns.set(rc={"figure.figsize":(15,5)}) 
sns.barplot(data = sales_state, x= "State", y= "Amount")
plt.show()

# group by marital status

cx = sns.countplot(data = df , x= "Marital_Status")
for bars in cx.containers:
    cx.bar_label(bars)
plt.show()

#Chart for marital status wise spend

sales_ms = df.groupby(["Marital_Status","Gender"],as_index=False)["Amount"].sum().sort_values(by= "Amount", ascending=False)
sns.barplot(data = sales_ms, x= "Marital_Status", y= "Amount", hue= "Gender")
plt.show()


# sort by Occupation

sns.set(rc={"figure.figsize":(20,5)})
dx = sns.countplot(data = df, x = "Occupation")

for bars in dx.containers:
    dx.bar_label(bars)
plt.show()

# occupation wise spend

sales_o = df.groupby(["Occupation"],as_index=False)["Amount"].sum().sort_values(by= "Amount", ascending=False)
sns.set(rc={"figure.figsize":(20,5)})
sns.barplot(data= sales_o , x = "Occupation",y= "Amount")
plt.show()

# product category

sns.set(rc= {"figure.figsize":(20,5)})
ex = sns.countplot(data = df, x = "Product_Category")
for bars in ex.containers:
    ex.bar_label(bars)
plt.show()

# product category wise spend
sales_pc = df.groupby(["Product_Category"],as_index=False)["Amount"].sum().sort_values(by= "Amount",ascending=False)
sns.set(rc={"figure.figsize":(20,5)})
sns.barplot(data = sales_pc, x = "Product_Category", y = "Amount")
plt.show()

# top 10 most sold products 

fig1, ax1 = plt.subplots(figsize=(12,7))
df.groupby('Product_ID')['Orders'].sum().nlargest(10).sort_values(ascending=False).plot(kind='bar')

#Conclusion :- Married women age group 26-35 yrs from Up, Maharastra and Karnataka working in IT, Healthcare and Aviation are more likely
#buy products from food, clothing and electronics category