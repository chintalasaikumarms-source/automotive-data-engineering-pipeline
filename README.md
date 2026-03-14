# Automotive Data Engineering Pipeline

## Project Overview

This project demonstrates a complete data engineering pipeline that
extracts automotive datasets, transforms and enriches the data, loads it
into a PostgreSQL data warehouse, and visualizes insights using a
Streamlit dashboard.

The pipeline integrates multiple datasets and enables analytics related
to pricing, performance, and fuel distribution of different car brands.

------------------------------------------------------------------------

## Project Architecture

Raw Data Sources 
        ↓ 
Extract (Python ETL Scripts) 
        ↓ 
Transform (DataCleaning + Feature Engineering)
        ↓
Load (PostgreSQL Data Warehouse)
        ↓
Analytics Dashboard (Streamlit)

------------------------------------------------------------------------

## Datasets Used

1.  Cars Dataset (Kaggle)
    -   Information about car models, price, horsepower, speed, engine
        type, and fuel type.
2.  Brand Country Dataset
    -   Custom dataset mapping car companies to country, founding year,
        and region.

These datasets are merged using the company/brand name.

------------------------------------------------------------------------

## ETL Pipeline

### Extract

Data is extracted from: - cars_dataset_2025.csv - brand_country.csv

### Transform

Transformations include: - Cleaning numeric values (price, horsepower,
torque, speed) - Normalizing fuel types - Merging datasets using company
name - Creating analytical columns: - price_category -
performance_category - speed_category

### Load

The cleaned dataset is loaded into PostgreSQL using SQLAlchemy.

Warehouse table: cars_analytics

------------------------------------------------------------------------

## Dashboard

The Streamlit dashboard provides interactive analytics including:

KPI Metrics - Total Records - Number of Companies - Average Price -
Average Horsepower

Analytics Sections - Pricing Analytics - Performance Analytics - Market
Composition - Data Preview

------------------------------------------------------------------------

## Project Structure

automotive-data-pipeline/
│
├── data/
│   ├── cars_dataset_2025.csv
│   └── brand_country.csv
│
├── src/
│   ├── extract.py
│   ├── transform.py
│   ├── load.py
│   └── main.py
│
├── dashboard/
│   └── app.py
│
├── screenshots/
│
├── requirements.txt
├── README.md

------------------------------------------------------------------------

### Setup Instructions

1. Clone the repository
git clone https://github.com/chintalasaikumarms-source/automotive-data-engineering-pipeline.git  
cd automotive-data-engineering-pipeline

2. Install dependencies
pip install -r requirements.txt

3. Create PostgreSQL database
createdb automotive_db

4. Run ETL pipeline
cd src  
python3 main.py

5. Run dashboard
streamlit run dashboard/app.py

------------------------------------------------------------------------

## Technologies Used

-   Python
-   Pandas
-   PostgreSQL
-   SQLAlchemy
-   Streamlit
-   Matplotlib
-   python-dotenv

------------------------------------------------------------------------

## Business Insights

The dashboard helps answer questions such as:

-   Which companies produce the most expensive cars?
-   Which brands manufacture the most powerful vehicles?
-   What is the relationship between horsepower and price?
-   What fuel types dominate the automotive market?
