# Interview Questions & Answers

If you put this project on your resume, expect to be asked about it. Here are common technical and behavioral questions related to this project.

## Technical Questions (SQL & Data)

**Q1: How did you handle missing data in your Python script?**
*Answer:* I used Pandas for data cleaning. For numeric columns like `quantity`, I imputed missing values using the median to avoid skewing the data with outliers. For missing delivery dates, I created business logic: if it was missing, it meant the order was either 'Cancelled' or 'In Transit', which I flagged in a separate categorical status column.

**Q2: Explain a complex SQL query you used in this project.**
*Answer:* I used a Common Table Expression (CTE) combined with Window Functions to rank supplier performance. First, the CTE aggregated the total orders and the count of delayed orders per supplier. Then, in the main query, I used the `RANK() OVER(ORDER BY defect_rate ASC)` function to rank suppliers based on their reliability, allowing the business to easily see the top and bottom performers.

**Q3: What is the difference between a Star Schema and a Snowflake Schema? Which did you use?**
*Answer:* A Star Schema has a central fact table directly connected to denormalized dimension tables. A Snowflake Schema normalizes those dimension tables into multiple related tables. For this project, I leaned towards a Snowflake/Relational schema because `Orders` tied to `Warehouses`, and `Inventory` tied to both `Warehouses` and `Suppliers`. In a pure BI setting, I would flatten the dimensions to create a strict Star Schema for faster Power BI performance.

## Technical Questions (Power BI & DAX)

**Q4: How did you calculate the Delivery Success Rate in DAX?**
*Answer:* I used the `DIVIDE` function to handle potential divide-by-zero errors. The numerator used `CALCULATE(COUNTROWS(Orders), Orders[is_delayed] = 0, Orders[status] = "Delivered")` and the denominator was the total count of delivered orders.

**Q5: Why did you use Power Query in Excel instead of just opening the CSV?**
*Answer:* Power Query allows for a repeatable ETL process. Since the raw data updates periodically, Power Query allows me to build the cleaning steps once. Next time the data updates, I just click 'Refresh'. It also allows me to load data directly into the Data Model (Power Pivot) to handle files larger than Excel's 1 million row limit and build robust relationships.

## Machine Learning Questions

**Q6: Why did you choose Random Forest for predicting delays?**
*Answer:* Delivery delays are influenced by complex, non-linear relationships between categorical variables (like specific suppliers or warehouses). Random Forest handles non-linear data well, requires minimal hyperparameter tuning to get a decent baseline, and handles categorical data (once One-Hot Encoded) very effectively without worrying about feature scaling.

**Q7: How did you evaluate the performance of your forecasting model?**
*Answer:* *[If you expanded the code]* I split the time series data into a train and test set (chronologically). I used metrics like Mean Absolute Error (MAE) and Root Mean Squared Error (RMSE) to measure how far off the predicted demand was from the actual demand.

## Behavioral / Business Questions

**Q8: If the Executive Dashboard shows a sudden drop in Delivery Success Rate, how would you use your project to find the root cause?**
*Answer:* I would start at the Executive Dashboard and drill through to the 'Logistics & Delivery' page. I'd use the Decomposition Tree visual to break down the delay percentage by Warehouse, then by Category, and then by Supplier. This would quickly tell me if the issue is a specific warehouse facing a bottleneck, or a specific supplier failing to deliver components on time.

**Q9: What was the most challenging part of this project?**
*Answer:* *[Personalize this]* Ensuring data consistency across the synthetic datasets was challenging. For example, making sure that an order placed for a product actually matched the warehouse where that product was stored, and logically simulating delivery dates so the delays mathematically made sense for the machine learning model to learn from.
