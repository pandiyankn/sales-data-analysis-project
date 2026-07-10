# Retail Sales Data Analysis — Mini Project

## Overview
A end-to-end data analytics mini project that cleans a messy retail sales dataset, analyzes it to answer key business questions, visualizes the findings, and delivers data-backed recommendations.

## Objective
Identify which product categories, regions, and time periods drive the most sales and profit — and flag any areas of concern (e.g. high sales but low profit).

## Dataset
- `data/raw_sales_data.csv` — raw dataset (815 rows) with intentional real-world data issues: duplicate rows, missing values, inconsistent text formatting
- `data/cleaned_sales_data.csv` — cleaned dataset (801 rows) ready for analysis
- Columns: OrderID, OrderDate, Region, Category, Product, Customer, Quantity, UnitPrice, Sales, Profit

## Tools Used
- Python
- Pandas (data cleaning & aggregation)
- Matplotlib (visualization)

## Steps Performed
1. **Data Cleaning**
   - Removed duplicate rows
   - Standardized inconsistent category text (casing/spacing)
   - Filled missing region values as "Unknown" (preserved rows instead of dropping)
   - Filled missing profit values using the category-wise median (robust to outliers)
2. **Exploratory Analysis** — answered:
   - Which category has highest sales & profit?
   - Which region contributes most sales?
   - What's the monthly sales trend?
   - Who are the top 5 customers by sales?
   - Which category is profitable vs. weak on margin?
3. **Visualization** — 4 charts (bar, line, pie, horizontal bar) saved in `charts/`
4. **Insights & Recommendations** — summarized in `insights_summary.txt`

## Key Findings
- **Technology** is the top category by both sales and profit
- **Furniture** has strong sales but the weakest profit margin — a potential pricing/discount issue
- **East** region leads in total sales
- **February** was the peak sales month
- A small number of top customers contribute a disproportionate share of revenue

## Recommendation
Focus marketing investment on Technology and the East region; review discount/pricing strategy for Furniture to improve margins; investigate what drove February's strong performance to replicate it in other months.

## How to Run
```bash
pip install pandas matplotlib
python analysis.py
```
Run this from inside the project folder (so it can find the `data/` folder).

## Folder Structure
```
Sales-Analysis-Mini-Project/
├── data/
│   ├── raw_sales_data.csv
│   └── cleaned_sales_data.csv
├── charts/
│   ├── chart1_category.png
│   ├── chart2_monthly_trend.png
│   ├── chart3_region_pie.png
│   └── chart4_top_customers.png
├── analysis.py
├── insights_summary.txt
└── README.md
```
