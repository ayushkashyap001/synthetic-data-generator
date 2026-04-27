# Find missingvalues
SELECT *
FROM sales
WHERE Price IS NULL;

#find duplicates
SELECT Order_ID, COUNT(*)
FROM sales
GROUP BY Order_ID
HAVING COUNT(*) > 1;

#Find anomalies
SELECT *
FROM sales
WHERE Quantity > 100;

#Rank highest sales orders (Window Function)
SELECT Order_ID,
Total_Sales,
RANK() OVER(ORDER BY Total_Sales DESC) AS sales_rank
FROM sales;

#Compare each orderwith average sales
SELECT Order_ID,
Total_Sales,
AVG(Total_Sales) OVER() AS avg_sales
FROM sales;

#Flag anomalies for review
SELECT Order_ID,
Quantity,
CASE
WHEN Quantity > 100 THEN 'Anomaly'
ELSE 'Normal'
END AS flag
FROM sales;