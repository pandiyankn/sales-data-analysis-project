import pandas as pd
import matplotlib.pyplot as plt

# ---------- STEP 1: LOAD & CLEAN ----------
df = pd.read_csv('data/raw_sales_data.csv', parse_dates=['OrderDate'])

print("BEFORE CLEANING:", df.shape)
print("Duplicates:", df.duplicated().sum())
print("Missing values:\n", df.isnull().sum())

# 1. Remove exact duplicates
df = df.drop_duplicates()

# 2. Fix inconsistent text (Category had extra spaces/uppercase)
df['Category'] = df['Category'].str.strip().str.title()

# 3. Handle missing Region -> fill with 'Unknown' (or drop, here we keep and label)
df['Region'] = df['Region'].fillna('Unknown')

# 4. Handle missing Profit -> fill with median profit of that category
df['Profit'] = df.groupby('Category')['Profit'].transform(lambda x: x.fillna(x.median()))

# 5. Add helper columns
df['Month'] = df['OrderDate'].dt.to_period('M').astype(str)
df['ProfitMargin'] = (df['Profit'] / df['Sales']) * 100

df.to_csv('data/cleaned_sales_data.csv', index=False)

print("\nAFTER CLEANING:", df.shape)
print("Duplicates:", df.duplicated().sum())
print("Missing values:\n", df.isnull().sum())

# ---------- STEP 2: BUSINESS QUESTIONS ----------
print("\n--- Q1: Sales & Profit by Category ---")
cat_summary = df.groupby('Category')[['Sales','Profit']].sum().sort_values('Sales', ascending=False)
print(cat_summary)

print("\n--- Q2: Sales by Region ---")
region_summary = df.groupby('Region')['Sales'].sum().sort_values(ascending=False)
print(region_summary)

print("\n--- Q3: Monthly Sales Trend ---")
monthly_summary = df.groupby('Month')['Sales'].sum().sort_index()
print(monthly_summary)

print("\n--- Q4: Top 5 Customers by Sales ---")
top_customers = df.groupby('Customer')['Sales'].sum().sort_values(ascending=False).head(5)
print(top_customers)

print("\n--- Q5: Most Profitable vs Loss-Making Categories ---")
print(cat_summary.sort_values('Profit'))

# ---------- STEP 3: VISUALIZATIONS ----------
plt.style.use('seaborn-v0_8-whitegrid')

# Chart 1: Sales & Profit by Category (bar)
fig, ax = plt.subplots(figsize=(7,5))
cat_summary.plot(kind='bar', ax=ax, color=['#4C72B0','#DD8452'])
ax.set_title('Sales vs Profit by Category')
ax.set_ylabel('Amount ($)')
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig('charts/chart1_category.png', dpi=120)
plt.close()

# Chart 2: Monthly Sales Trend (line)
fig, ax = plt.subplots(figsize=(8,5))
monthly_summary.plot(kind='line', marker='o', ax=ax, color='#55A868')
ax.set_title('Monthly Sales Trend (2024)')
ax.set_ylabel('Sales ($)')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('charts/chart2_monthly_trend.png', dpi=120)
plt.close()

# Chart 3: Region-wise sales share (pie)
fig, ax = plt.subplots(figsize=(6,6))
region_summary.plot(kind='pie', ax=ax, autopct='%1.1f%%', ylabel='')
ax.set_title('Sales Share by Region')
plt.tight_layout()
plt.savefig('charts/chart3_region_pie.png', dpi=120)
plt.close()

# Chart 4: Top 5 customers (bar)
fig, ax = plt.subplots(figsize=(7,5))
top_customers.plot(kind='barh', ax=ax, color='#C44E52')
ax.set_title('Top 5 Customers by Sales')
ax.set_xlabel('Sales ($)')
ax.invert_yaxis()
plt.tight_layout()
plt.savefig('charts/chart4_top_customers.png', dpi=120)
plt.close()

print("\nAll charts saved successfully.")

# ---------- STEP 4: INSIGHTS ----------
best_cat = cat_summary['Sales'].idxmax()
worst_profit_cat = cat_summary['Profit'].idxmin()
best_region = region_summary.idxmax()
best_month = monthly_summary.idxmax()
top_cust = top_customers.index[0]

insights = f"""
KEY INSIGHTS:
1. '{best_cat}' generates the highest total sales among all categories.
2. '{worst_profit_cat}' has the lowest profit (check for high discounts or high return costs).
3. '{best_region}' region contributes the largest share of total sales.
4. '{best_month}' was the strongest sales month — worth investigating what drove it (season/promo).
5. Top customer '{top_cust}' alone contributes a large share of revenue — a good candidate for loyalty offers.

RECOMMENDATION:
Focus marketing spend on {best_region} and {best_cat}, review pricing/discount strategy for
'{worst_profit_cat}' since sales are decent but profit is weak, and replicate whatever
drove strong performance in {best_month} in other months.
"""
print(insights)

with open('insights_summary.txt', 'w') as f:
    f.write(insights)
