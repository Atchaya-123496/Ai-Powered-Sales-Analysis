SHOW DATABASES;
USE SuperstoreDB;
SHOW TABLES;
DESCRIBE superstore_clean;
SELECT COUNT(*) AS Total_Rows
FROM superstore_clean;
SELECT
    SUM(CASE WHEN Order_Date IS NULL THEN 1 ELSE 0 END) AS Missing_Order_Date,
    SUM(CASE WHEN Ship_Date IS NULL THEN 1 ELSE 0 END) AS Missing_Ship_Date,
    SUM(CASE WHEN Sales IS NULL THEN 1 ELSE 0 END) AS Missing_Sales,
    SUM(CASE WHEN Profit IS NULL THEN 1 ELSE 0 END) AS Missing_Profit
FROM superstore_clean;
SELECT
    COUNT(*) AS Total_Rows,
    COUNT(DISTINCT Row_ID) AS Unique_Row_IDs
FROM superstore_clean;
SELECT *
FROM superstore_clean
LIMIT 10;
SELECT
    SUM(Sales) AS Total_Sales,
    SUM(Profit) AS Total_Profit,
    AVG(Sales) AS Average_Sales,
    COUNT(DISTINCT Order_ID) AS Total_Orders
FROM superstore_clean;
SELECT
    Category,
    SUM(Sales) AS Total_Sales,
    SUM(Profit) AS Total_Profit
FROM superstore_clean
GROUP BY Category
ORDER BY Total_Sales DESC;
SELECT
    Region,
    SUM(Sales) AS Total_Sales,
    SUM(Profit) AS Total_Profit
FROM superstore_clean
GROUP BY Region
ORDER BY Total_Sales DESC;
SELECT
    State,
    SUM(Sales) AS Total_Sales,
    SUM(Profit) AS Total_Profit
FROM superstore_clean
GROUP BY State
ORDER BY Total_Sales DESC
LIMIT 10;
SELECT
    Sub_Category,
    SUM(Sales) AS Total_Sales,
    SUM(Profit) AS Total_Profit
FROM superstore_clean
GROUP BY Sub_Category
ORDER BY Total_Sales DESC;
SELECT
    YEAR(Order_Date) AS Order_Year,
    SUM(Sales) AS Total_Sales,
    SUM(Profit) AS Total_Profit
FROM superstore_clean
GROUP BY YEAR(Order_Date)
ORDER BY Order_Year;
SELECT
    YEAR(Order_Date) AS Order_Year,
    MONTH(Order_Date) AS Order_Month,
    SUM(Sales) AS Monthly_Sales
FROM superstore_clean
GROUP BY
    YEAR(Order_Date),
    MONTH(Order_Date)
ORDER BY
    Order_Year,
    Order_Month;
    SELECT
    Segment,
    SUM(Sales) AS Total_Sales,
    SUM(Profit) AS Total_Profit,
    COUNT(DISTINCT Order_ID) AS Total_Orders
FROM superstore_clean
GROUP BY Segment
ORDER BY Total_Sales DESC;
SELECT
    Customer_ID,
    Customer_Name,
    SUM(Sales) AS Total_Sales,
    SUM(Profit) AS Total_Profit
FROM superstore_clean
GROUP BY Customer_ID, Customer_Name
ORDER BY Total_Sales DESC
LIMIT 10;
SELECT
    Product_ID,
    Product_Name,
    SUM(Sales) AS Total_Sales,
    SUM(Profit) AS Total_Profit
FROM superstore_clean
GROUP BY Product_ID, Product_Name
ORDER BY Total_Sales DESC
LIMIT 10;
SELECT
    Product_ID,
    Product_Name,
    SUM(Sales) AS Total_Sales,
    SUM(Profit) AS Total_Profit
FROM superstore_clean
GROUP BY Product_ID, Product_Name
ORDER BY Total_Profit DESC
LIMIT 10;
SELECT
    Product_ID,
    Product_Name,
    SUM(Sales) AS Total_Sales,
    SUM(Profit) AS Total_Profit
FROM superstore_clean
GROUP BY Product_ID, Product_Name
HAVING SUM(Profit) < 0
ORDER BY Total_Profit ASC
LIMIT 10;
SELECT
    Discount,
    COUNT(*) AS Total_Orders,
    SUM(Sales) AS Total_Sales,
    SUM(Profit) AS Total_Profit,
    AVG(Profit) AS Average_Profit
FROM superstore_clean
GROUP BY Discount
ORDER BY Discount;
SELECT
    Ship_Mode,
    COUNT(DISTINCT Order_ID) AS Total_Orders,
    SUM(Sales) AS Total_Sales,
    SUM(Profit) AS Total_Profit,
    AVG(DATEDIFF(Ship_Date, Order_Date)) AS Average_Shipping_Days
FROM superstore_clean
GROUP BY Ship_Mode
ORDER BY Total_Orders DESC;
SELECT
    COUNT(DISTINCT Order_ID) AS Total_Orders,
    SUM(Sales) AS Total_Sales,
    SUM(Sales) / COUNT(DISTINCT Order_ID) AS Average_Order_Value
FROM superstore_clean;
SELECT
    City,
    State,
    SUM(Sales) AS Total_Sales,
    SUM(Profit) AS Total_Profit
FROM superstore_clean
GROUP BY City, State
ORDER BY Total_Sales DESC
LIMIT 10;
SELECT
    Category,
    SUM(Sales) AS Total_Sales,
    SUM(Profit) AS Total_Profit,
    ROUND(
        (SUM(Profit) / SUM(Sales)) * 100,
        2
    ) AS Profit_Margin_Percentage
FROM superstore_clean
GROUP BY Category
ORDER BY Profit_Margin_Percentage DESC;
SELECT
    Order_Date,
    Sales,
    SUM(Sales) OVER (
        ORDER BY Order_Date
    ) AS Running_Total_Sales
FROM superstore_clean
ORDER BY Order_Date;
SELECT
    Product_ID,
    Product_Name,
    Total_Sales,
    RANK() OVER (
        ORDER BY Total_Sales DESC
    ) AS Sales_Rank
FROM (
    SELECT
        Product_ID,
        Product_Name,
        SUM(Sales) AS Total_Sales
    FROM superstore_clean
    GROUP BY Product_ID, Product_Name
) AS Product_Sales;
SELECT
    Customer_ID,
    Customer_Name,
    Total_Profit,
    DENSE_RANK() OVER (
        ORDER BY Total_Profit DESC
    ) AS Profit_Rank
FROM (
    SELECT
        Customer_ID,
        Customer_Name,
        SUM(Profit) AS Total_Profit
    FROM superstore_clean
    GROUP BY Customer_ID, Customer_Name
) AS Customer_Profit;
SELECT
    Category,
    COUNT(*) AS Total_Records,
    ROUND(SUM(Sales), 2) AS Total_Sales,
    ROUND(SUM(Profit), 2) AS Total_Profit,
    ROUND(AVG(Discount) * 100, 2) AS Average_Discount_Percentage,
    ROUND((SUM(Profit) / SUM(Sales)) * 100, 2) AS Profit_Margin
FROM superstore_clean
GROUP BY Category
ORDER BY Total_Profit DESC;
