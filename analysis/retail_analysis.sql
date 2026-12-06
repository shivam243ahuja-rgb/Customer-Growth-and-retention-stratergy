-- SQL Server. Import both workbook sheets into dbo.RetailRaw with these columns:
-- Invoice nvarchar(50), StockCode nvarchar(50), Description nvarchar(255),
-- Quantity nvarchar(50), InvoiceDate nvarchar(100), Price nvarchar(50),
-- CustomerID nvarchar(50), Country nvarchar(100).
-- Use unambiguous ISO date strings at import.
WITH typed AS (
 SELECT TRIM(Invoice) AS Invoice, TRIM(StockCode) AS StockCode,
 Description, TRY_CONVERT(int,Quantity) AS Quantity,
 TRY_CONVERT(datetime2,InvoiceDate,126) AS InvoiceDate,
 TRY_CONVERT(decimal(19,4),Price) AS Price,
 NULLIF(TRIM(CustomerID),'') AS CustomerID, Country
 FROM dbo.RetailRaw
), valid AS (
 SELECT DISTINCT Invoice,StockCode,Description,Quantity,InvoiceDate,Price,CustomerID,Country
 FROM typed WHERE Invoice IS NOT NULL AND Invoice NOT LIKE 'C%'
 AND Quantity>0 AND Price>0 AND InvoiceDate IS NOT NULL AND CustomerID IS NOT NULL
)
SELECT *,Quantity*Price AS Revenue INTO #Clean FROM valid;
-- Customer value and churn: fixed snapshot after latest valid purchase.
DECLARE @asof date = (SELECT DATEADD(day,1,CAST(MAX(InvoiceDate) AS date)) FROM #Clean);
SELECT CustomerID,DATEDIFF(day,MAX(CAST(InvoiceDate AS date)),@asof) AS Recency,
 COUNT(DISTINCT Invoice) AS Frequency,SUM(Revenue) AS Monetary
INTO #RFM FROM #Clean GROUP BY CustomerID;
SELECT COUNT(*) AS Customers, SUM(Monetary) AS GrossRevenue,
 AVG(CAST(CASE WHEN Recency>=90 THEN 1 ELSE 0 END AS decimal(12,6))) AS ChurnProxy
FROM #RFM;
-- Revenue concentration: highest spenders, deterministic ranking.
WITH ranked AS (
 SELECT *,ROW_NUMBER() OVER(ORDER BY Monetary DESC,CustomerID) AS rn,
 COUNT(*) OVER() AS n FROM #RFM
)
SELECT SUM(CASE WHEN rn<=CEILING(n*0.22) THEN Monetary ELSE 0 END)/NULLIF(SUM(Monetary),0) AS Top22PctRevenueShare
FROM ranked;
-- Seasonality and geography.
SELECT YEAR(InvoiceDate) AS SalesYear,MONTH(InvoiceDate) AS SalesMonth,
 Country,SUM(Revenue) AS GrossRevenue,COUNT(DISTINCT Invoice) AS Orders
FROM #Clean GROUP BY YEAR(InvoiceDate),MONTH(InvoiceDate),Country
ORDER BY SalesYear,SalesMonth,Country;
