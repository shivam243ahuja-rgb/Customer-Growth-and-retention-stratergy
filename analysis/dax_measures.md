# Power BI measures

Import customer_rfm.csv as Customers (one row per customer) and monthly_market_summary.csv as MonthlySales. Use the segment and churn fields for customer visuals. Do not apply transaction-date filters to snapshot churn as though it were a historical churn rate.

```dax
Customers Count = DISTINCTCOUNT(Customers[CustomerID])
Gross Revenue GBP = SUM(Customers[Monetary])
Churned Customers = CALCULATE([Customers Count], Customers[Churned] = TRUE())
Churn Proxy = DIVIDE([Churned Customers], [Customers Count])
Average Customer Value = DIVIDE([Gross Revenue GBP], [Customers Count])
Segment Revenue Share = DIVIDE([Gross Revenue GBP], CALCULATE([Gross Revenue GBP], REMOVEFILTERS(Customers[Segment])))
Monthly Revenue GBP = SUM(MonthlySales[Revenue])
```

Format ratios as percentages. Validate totals against Python output. Gross revenue excludes returns and is not profit.
