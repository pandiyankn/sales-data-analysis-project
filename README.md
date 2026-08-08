# 🛒 Retail Sales Data Analysis

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Cleaning-150458?logo=pandas&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-Visualization-11557c)
![Status](https://img.shields.io/badge/Status-Complete-brightgreen)

A data analysis project that cleans, explores, and visualizes retail sales data to uncover business-critical insights — including a hidden profit-margin issue that raw revenue numbers alone don't reveal.

---

## 📌 Overview

Retail businesses often look at revenue as the main success metric — but revenue alone can hide problems. This project digs into **800+ records** of retail transaction data to separate "high sales" from "high profit," and finds a category where the two don't match.

## 🎯 Objective

Analyze sales and profit performance across category, region, and time to answer:
- Which categories drive revenue *and* profit — and which don't?
- Are there regional or seasonal patterns worth acting on?
- Where should the business focus to improve profitability, not just sales volume?

## 🗂️ Dataset

| Detail | Description |
|---|---|
| Size | 800+ transaction records |
| Format | Raw CSV with real-world data issues (duplicates, missing values, inconsistent labels) |
| Key columns | Category, Sub-Category, Region, Sales, Profit, Order Date |

## 🛠️ Tools Used

Python · Pandas · Matplotlib

## 🔍 Process

1. **Data Cleaning** — removed duplicate records, handled missing values, and standardized inconsistent categorical fields (e.g. mismatched category naming)
2. **Exploratory Data Analysis (EDA)** — examined sales and profit trends across category, region, and time period
3. **Visualization** — built 4 charts (bar, line, pie) to turn raw numbers into a clear, non-technical-friendly reporting layer
4. **Insight Generation** — cross-referenced sales volume against profit to find categories that look strong on the surface but underperform underneath

## 💡 Key Finding

> **The Furniture category generates strong sales volume but a disproportionately low profit margin** compared to other categories — a pattern invisible if you only look at revenue.

This kind of gap usually points to a **pricing, discounting, or supplier-cost issue** rather than a demand problem — since customers are clearly buying, but the business isn't capturing proportional profit.

## ✅ Recommendation

Investigate the Furniture category's cost structure and discount policy specifically. Since demand isn't the problem, the fix is more likely in **pricing strategy or supplier negotiation** than in marketing or sales push.

## 📊 Visualizations

4 charts included in `/charts`:
- Sales by Category (bar)
- Profit by Category (bar)
- Sales by Region (pie)
- Sales Trend Over Time (line)

## 🚀 How to Run

```bash
pip install pandas matplotlib
python analysis.py
```

Run from inside the project folder so the script can locate the dataset.

## 📁 Folder Structure
