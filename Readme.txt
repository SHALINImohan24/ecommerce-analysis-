Ecommerce Sales Analysis – Python | SQL | Power BI

Project Overview
This project demonstrates an end-to-end ecommerce data analysis workflow using **Python, SQL (MySQL), and Power BI**.  
The objective is to extract, validate, model, and visualize sales data to generate meaningful business insights.

Data Sources
- Ecommerce sales data stored in **MySQL**
- Multiple tables including:
  - Orders
  - Categories & Sub-categories
  - Sales Targets

Python – Data Extraction & Validation
Python was used to:
- Connect to MySQL database
- Extract data using SQL queries
- Validate data (NULL values, consistency checks)
- Perform basic exploratory analysis before loading into Power BI

Libraries Used:
- pandas  
- mysql-connector / sqlalchemy  

SQL – Data Preparation
SQL was used to:
- Create and manage tables in MySQL
- Perform joins and aggregations
- Create analytical views (sales_analysis_View)
- Prepare clean and structured data for reporting

Power BI – Data Modeling & Visualization

Data Modeling
- Data loaded into Power BI using database connection
- Implemented **Star Schema**
- Created dimension tables:
  - `Dim_Category`
  - `Dim_Date` (custom Date table using DAX)
- Established relationships between fact and dimension tables

DAX Measures
- Total Sales  
- Total Profit  
- Profit Margin %  
- Total Orders  
- Total Quantity  

Dashboard Visualizations
- KPI Cards (Sales, Profit, Margin, Orders, Quantity)
- Sales Trend by Date
- Sales by Category & Sub-category
- State-wise Sales & Profit (Map)
- Quantity vs Profit Scatter Plot
- Interactive slicers (Category, State)

Key Insights
- Electronics category generates the highest revenue
- Some regions show high sales but low profit margins
- Sub-category performance varies significantly
- Higher sales quantity does not always result in higher profit

Tools & Technologies
- Python  
- MySQL  
- SQL  
- Power BI  
- DAX 

Conclusion
  This project highlights practical experience in **Python-based data validation**, **SQL-driven data preparation**, and **Power BI data modeling and visualization**, making it a strong portfolio project for a Data Analyst role.


