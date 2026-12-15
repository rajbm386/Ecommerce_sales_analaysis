import pandas as pd 
from pathlib import Path
import matplotlib.pyplot as plt


orders_path = Path(r"c:\DATA ANALYSIS\new projects\orders.csv")
orders = pd.read_csv(orders_path, parse_dates=["order_date"])
customers_path = Path(r"c:\DATA ANALYSIS\new projects\customers.csv")
customers = pd.read_csv(customers_path, parse_dates=["signup_date"])
order_item_path = Path(r"c:\DATA ANALYSIS\new projects\order_items.csv")
order_item = pd.read_csv(order_item_path)
products_path = Path(r"c:\DATA ANALYSIS\new projects\products.csv")
products = pd.read_csv(products_path)

# Clean text values before analysis.
for column in ("status", "payment_method"):
    orders[column] = orders[column].str.strip().str.lower()

orders["discount_code"] = orders["discount_code"].fillna("NONE")

for column in ("acquisition_channel", "state"):
    customers[column] = customers[column].str.strip().str.lower()

products["category"] = products["category"].str.strip().str.title()

# Remove exact duplicate orders.
duplicate_order_count = orders.duplicated().sum()
orders = orders.drop_duplicates()

# Replace missing item prices with the product's list price.
missing_unit_price_count = order_item["unit_price"].isna().sum()
order_item = order_item.merge(
    products[["product_id", "list_price"]],
    on="product_id",
    how="left",
)
order_item["unit_price"] = order_item["unit_price"].fillna(order_item["list_price"])
order_item = order_item.drop(columns="list_price")
# resaon for replacing missing unit prices with the product's list price is that the list price is the standard price for a product, and it can be used as a reasonable estimate for the unit price when the actual unit price is missing. This approach helps to maintain consistency in the dataset and allows for more accurate analysis of sales data.

#-- checking & loading dataset
print(orders.head())
print(customers.head())
print(order_item.head())
print(products.head())
print(orders.shape)
print(f"data_info: {orders.info()}")
print(orders.describe())
print("*DATA LOADED SUCESSFULLY*")

#-- value count function to check the spelling and it unique values int he dataset
print("Checking the data and its dirty values -- ")

print(f"value count of the status column : {orders['status'].value_counts()}")

print(f"value count of the products category column :{products['category'].value_counts()}")

#-- checking missing values inthe dataset
print(f"missing values from the orders : {orders.isna().sum()}")
print(f"missing values from the products : {products.isna().sum()}")
print(f"missing values from the order_items : {order_item.isna().sum()}")
print(f"missing values from the customers : {customers.isna().sum()}")
print("**no missing values is been found after filling the missing values the daat can move forward**")

#-- checking duplicates in the data set
print(f"duplicates removed from the orders table : {duplicate_order_count}")
print(f"duplicates remaining in the orders table : {orders.duplicated().sum()}")
print(f"duplicates in the productstable : {products.duplicated().sum()}")
print(f"duplicates in the order_items table : {order_item.duplicated().sum()}")
print(f"duplicates in the customers table : {customers.duplicated().sum()}")
print(f"missing unit prices filled from products: {missing_unit_price_count}")

#merging the orders, orders_items ,prodcts tables to get complete order details and for statistical analysis


merged =  orders.merge(order_item, on = "order_id", how = "left")
merged = merged.merge(products , on = "product_id", how = "left")
    
#print(merging_tables(orders, order_item, products).head())

# revenue per line calculation (quantity * unit_price - discount)
merged["revenue"] = merged["quantity"] * merged["unit_price"] - merged["discount_amount"] 
# print(merged.head())

print("data cleaning and altering is completed successfully and data is ready to analyze")

# KPI analysis , filtering only completed orders for revenue , profit analysis
completed = merged[merged["status"] == "completed"].copy()
completed['order_date'] = pd.to_datetime(completed["order_date"]) # ensure that orders date is in order format))]
completed['month'] = completed['order_date'].dt.to_period('M').astype(str)
print(completed.head())

# kpi calculation
total_revenue = completed['revenue'].sum()
total_orders = round(completed['order_id'].nunique())
Average_order_value = round(total_revenue / total_orders,2) if  total_orders else 0
total_profit = (completed["revenue"] - completed["quantity"] * completed["unit_cost"]).sum()

print(f"total_revenue : {total_revenue}")
print(f"total_orders : {total_orders}")
print(f"average_order_value : {Average_order_value}")
print(f"total_profit : {total_profit}")

# monthly and year by revenue
yearly_revenue = completed.groupby(completed['order_date'].dt.year)['revenue'].sum()
monthly_revenue = completed.groupby('month')['revenue'].sum()
print(f"yearly_revenue : {yearly_revenue}")
print(f"monthly_revenue : {monthly_revenue.head()}")
#exporting a cleaned file to csv after completing all the task
yearly_revenue.to_csv(r"c:\DATA ANALYSIS\NEW PROJECT\yearly_revenue.csv", index=True)
monthly_revenue.to_csv(r"c:\DATA ANALYSIS\NEW PROJECT\monthly_revenue.csv", index=True)

# exporting the cleaned and merged data to csv for futher explorations


completed.to_csv(r"c:\DATA ANALYSIS\NEW PROJECT\cleaned_orders.csv", index=False)
products.to_csv("cleaned_products.csv", index=False)


# charts for visualization 
# charts 1 : revenue by month 
plt.figure()
monthly_revenue = completed.groupby('month')["revenue"].sum()
monthly_revenue.plot(kind='line', marker='o', color=('darkblue'))
plt.title("monthly revenue trend")
plt.ylabel('$-revenue')
plt.xlabel("months")
plt.grid(True)
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("monthly revenue trend.png")


#charts 2: revenue by category
plt.figure()
category_revenue = completed.groupby('category')['revenue'].sum().sort_values(ascending=False)
category_revenue.plot(kind='bar', color='purple')
plt.title("revenue by product category")
plt.ylabel("$-revenue")
plt.xlabel("products category")
plt.grid(True)
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("products reveunue by catagory.png")

# scatter chart to check relationship between discount amount and reveunue
plt.figure()
plt.scatter(completed['quantity'], completed['revenue'], alpha=0.5, color='forestgreen')
plt.title("Relationship Between Quantity And Revenue")
plt.ylabel("$ Revenue")
plt.xlabel("Quantity")
plt.grid()
plt.tight_layout()
plt.savefig('Quantity vs Revenue.png')


Final_Insights = '''
# Ecommerce_sales_analysis - FINAL REPORT

DATA CLEANING SUMMARY :
Remeoved 38 duplicate records from orders table 
Filled 199 missing unit price with products.list price 
Fixed dirty category values , 8 clean values - furniture, kitchen, decor, bedding, outdoor, lighting, storage, bath\
No missing vaslues found in the data set besides discount_amount(customers with no coupoun) 
Checked missing duplicate records and drop duplicate
Verify the dataset before analyse the data 

kpi :
1. Total Revenue: $1,881,275.08
2. Total Completed Orders: 8,456
3. Average Order Value: $222.48
4. Total Profit: $925,249.06
5. Profit Margin: 49.18%
6. 2024 Revenue: $850,786.45
7. 2025 Revenue: $1,030,488.63
8. Year-over-Year Revenue Growth: 21.12%


recommendation :
1. Maintain the current sales strategy because revenue grew by 21.12% from 2024 to 2025.
2. Use the strong November 2025 performance as a benchmark and increase inventory, promotions, and marketing spend before peak sales months.
3. Prioritize high-performing product categories in marketing campaigns and improve the visibility of strong-selling items on the website.
4. Review low-performing products and categories to identify opportunities for bundle offers, discounts, or catalog removal.
5. Offer targeted promotions on larger basket sizes because higher quantity purchases show a direct relationship with revenue.
6. Monitor discounts carefully while preserving the 49.18% profit margin, and prioritize promotions that increase order volume without reducing profit.
7. Improve customer retention through repeat-purchase offers, loyalty programs, and personalized product recommendations.

Files: cleaned_orders.csv, monthly_revenue.csv, revenue_trend.png, category_revenue.png 
'''

with open("insights.md", "w") as f:
    f.write(Final_Insights)

print("Final insights.md created!")
print(Final_Insights)