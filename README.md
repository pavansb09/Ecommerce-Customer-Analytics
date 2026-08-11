# 🛒 E-Commerce Customer Analytics

An end-to-end data analytics project that analyzes e-commerce transactions, customer behavior, product performance, and sales trends using **Python and Power BI**.

## 📌 Project Overview

This project transforms raw Online Retail transaction data into meaningful business insights through:

- Data preparation
- Data cleaning
- Exploratory Data Analysis (EDA)
- Business KPI analysis
- Interactive Power BI dashboards

## 🎯 Objectives

- Analyze overall sales performance
- Identify top-performing products
- Analyze customer purchasing behavior
- Identify high-value customers
- Compare revenue across countries
- Analyze monthly, quarterly, and weekday sales trends
- Build an interactive business intelligence dashboard

## 🗂️ Dataset

The project uses the **Online Retail II** dataset containing historical e-commerce transactions from 2009–2011.

Main columns include:

- Invoice
- StockCode
- Description
- Quantity
- InvoiceDate
- Price
- Customer ID
- Country

## 🛠️ Technologies

- **Python**
- **Pandas**
- **Matplotlib**
- **Power BI**
- **Excel**
- **Git & GitHub**
- **VS Code**

## 🔄 Project Workflow

```text
Online Retail II Dataset
        ↓
Data Preparation
        ↓
Data Cleaning
        ↓
Feature Engineering
        ↓
Exploratory Data Analysis
        ↓
Business KPI Analysis
        ↓
Power BI Dashboard
        ↓
Business Insights

🐍 Python Analysis

The Python workflow is divided into three scripts.

1. data_preparation.py
Loads both yearly worksheets
Standardizes column names
Combines the datasets
Creates the combined CSV dataset

2. data_cleaning.py
Checks missing values
Checks duplicate records
Removes duplicate rows
Converts invoice dates
Creates date features
Identifies cancelled transactions
Removes invalid sales records
Calculates transaction revenue

3. eda.py

Performs exploratory analysis including:

Business KPIs
Monthly revenue
Top products
Top countries
Top customers
Revenue by weekday
Revenue by quarter
Product quantity analysis
Revenue distribution
Data quality checks

📊 Key Results

Final analytical dataset:

Metric	Value
Records	1,007,913
Orders	40,077
Customers	5,878
Products Sold	11,205,148
Total Revenue	$20.48M
Average Order Value	$510.92
Average Customer Spend	$3,483.54

📈 Power BI Dashboard

The Power BI report contains 3 pages.

Page 1 — Executive Overview
Total Revenue
Total Orders
Total Customers
Products Sold
Average Order Value
Monthly Revenue Trend
Top Countries
Top Products
Revenue by Quarter
Revenue by Weekday
Top Customers

Page 2 — Customer Analysis
Total Customers
Total Orders
Average Customer Spend
Total Revenue
Top Customers by Revenue
Customers by Country
Top Countries by Revenue
Top Customers by Orders

Page 3 — Product & Sales Analysis
Total Revenue
Products Sold
Unique Products
Average Product Price
Top Products by Revenue
Top Products by Quantity
Revenue by Quarter
Revenue by Weekday

💡 Key Insights
Quarter 4 generated the highest revenue.
The United Kingdom contributed the majority of total revenue.
A small group of products generated a significant share of revenue.
Revenue is concentrated among a relatively small number of high-value customers.
Sales show clear seasonal patterns across months and quarters.

📁 Project Structure
Ecommerce-Customer-Analytics/
│
├── Dataset/
│   ├── online_retail_II.xlsx
│   ├── online_retail_combined.csv
│   └── online_retail_sales.csv
│
├── Python/
│   ├── data_preparation.py
│   ├── data_cleaning.py
│   └── eda.py
│
├── PowerBI/
│   └── Ecommerce_Customer_Analytics.pbix
│
├── Images/
│   └── Dashboard screenshots
│
└── README.md
⚠️ Data Quality

The project handles:

Duplicate records
Missing Customer IDs
Cancelled invoices
Negative quantities
Invalid prices
Date formatting
Multiple yearly datasets

Customer IDs were not available for every transaction, so customer-level analysis uses available customer identifiers.

🚀 Future Improvements
RFM customer segmentation
Customer lifetime value analysis
Sales forecasting
Customer churn prediction
Product recommendation analysis
Machine learning models

👨‍💻 Author

Pavan Barigal

B.E. Computer Science & Engineering — Data Science

Skills: Python • Power BI • Excel • SQL • Data Analytics

⭐ This project demonstrates an end-to-end workflow from raw transactional data → data cleaning → EDA → business insights → interactive Power BI dashboard.