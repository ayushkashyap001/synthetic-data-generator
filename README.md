# Synthetic E-Commerce ETL Pipeline

## 📌 Project Overview
This project is a complete ETL (Extract, Transform, Load) pipeline built using Python and SQL. It generates synthetic e-commerce sales data, processes it by adding realistic data issues, loads it into a database, and performs data profiling using SQL queries.

The goal of this project is to simulate a real-world data engineering workflow.

---

## ⚙️ Tech Stack
- Python (Pandas, Random)
- SQL (SQLite, Window Functions)
- CSV File Handling
- Data Engineering (ETL Pipeline)

---

## 🔄 ETL Pipeline

### 1. Extract
- Generated 5000+ synthetic e-commerce records
- Fields include Order_ID, Customer_ID, Product_Category, Quantity, Price, City, Payment_Method
- Saved raw dataset as CSV file

### 2. Transform
- Created new feature: Total_Sales = Quantity × Price
- Introduced real-world data issues:
  - Missing values
  - Duplicate records
  - Anomalies (outliers)
- Saved transformed dataset

### 3. Load
- Loaded transformed data into SQLite database (sales.db)
- Created sales table for SQL analysis

---

## 📊 SQL Analysis (Data Profiling)
Performed SQL queries to:

- Detect missing values
- Find duplicate records
- Identify anomalies in data
- Analyze total sales by city and product category
- Rank customers using window functions
- Compare sales against average values

---

## 🚀 Key Features
- End-to-end ETL pipeline
- Real-world data generation
- Data cleaning and transformation
- SQL-based data analysis
- Window functions for advanced analytics

---

## 📁 Project Structure
synthetic-data-generator/
├── data/
│   ├── raw_sales.csv
│   └── transformed_sales.csv
│
├── scripts/
│   ├── extract.py
│   ├── transform.py
│   └── load.py
│
├── sql/
│   └── profiling_queries.sql
│
└── README.md

---

## 👨‍💻 Author
Shree

---

## 💡 What I Learned
- Building ETL pipelines using Python
- Data cleaning and feature engineering
- SQL querying and window functions
- Handling real-world data quality issues
- Structuring end-to-end data projects