# Dataset: Online Retail II

Original data: https://archive.ics.uci.edu/dataset/502/online+retail+ii

Direct archive: https://archive.ics.uci.edu/static/public/502/online+retail+ii.zip

Citation: Chen, D. (2012). Online Retail II. UCI Machine Learning Repository. https://doi.org/10.24432/C5CG6D. CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).

Coverage: December 2009–December 2011; 1,067,371 raw transaction rows across two worksheets. This is historical anonymised retail data, not actual IKEA performance.

Extract the workbook into this directory as `online_retail_II.xlsx`. The raw workbook is not bundled. Run the Python script from repository root:
```sh
pip install -r requirements.txt
python analysis/rfm_analysis.py
```

Columns: Invoice, StockCode, Description, Quantity, InvoiceDate, Price, Customer ID, Country. Preserve the source workbook; record cleaning counts and changes. For SQL, load both sheets into dbo.RetailRaw using the column mapping in the script.
