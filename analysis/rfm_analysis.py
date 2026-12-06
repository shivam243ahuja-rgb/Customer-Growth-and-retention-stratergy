from pathlib import Path
import pandas as pd

root = Path(__file__).resolve().parents[1]
out = root / "outputs"
out.mkdir(exist_ok=True)
sheets = pd.read_excel(root / "data/online_retail_II.xlsx", sheet_name=None)
raw = pd.concat(sheets.values(), ignore_index=True)
raw.columns = raw.columns.str.strip()
for c in ["Quantity", "Price", "Customer ID"]:
    raw[c] = pd.to_numeric(raw[c], errors="coerce")
raw["InvoiceDate"] = pd.to_datetime(raw["InvoiceDate"], errors="coerce")
raw["Invoice"] = raw["Invoice"].astype("string").str.strip()
valid = raw.loc[
    raw["Invoice"].notna() & ~raw["Invoice"].str.upper().str.startswith("C", na=False)
    & raw["Customer ID"].notna() & raw["InvoiceDate"].notna()
    & (raw["Quantity"] > 0) & (raw["Price"] > 0)
].drop_duplicates().copy()
valid["CustomerID"] = valid["Customer ID"].astype("int64")
valid["Revenue"] = valid["Quantity"] * valid["Price"]
snapshot = valid["InvoiceDate"].max().normalize() + pd.Timedelta(days=1)
rfm = valid.groupby("CustomerID").agg(
    LastPurchase=("InvoiceDate", "max"), Frequency=("Invoice", "nunique"),
    Monetary=("Revenue", "sum")
)
rfm["Recency"] = (snapshot - rfm["LastPurchase"].dt.normalize()).dt.days
# Percentile scoring keeps tied values together; segment sizes need not be equal.
for col, score, ascending in [("Recency","R",False),("Frequency","F",True),("Monetary","M",True)]:
    rfm[score] = (rfm[col].rank(pct=True, ascending=ascending)*5).apply(lambda x: min(5,max(1,int(-(-x//1)))))
def segment(r):
    if r.R >= 4 and r.F >= 4 and r.M >= 4: return "Champions"
    if r.R <= 2 and r.F >= 3: return "At Risk"
    if r.R <= 2: return "Lost"
    if r.R >= 4 and r.F <= 2: return "New"
    if r.F >= 4: return "Loyal"
    return "Needs Attention"
rfm["Segment"] = rfm.apply(segment,axis=1)
rfm["Churned"] = rfm["Recency"] >= 90
rfm.to_csv(out/"customer_rfm.csv")
summary = rfm.groupby("Segment").agg(Customers=("Monetary","size"),Revenue=("Monetary","sum"),ChurnRate=("Churned","mean"),AverageCustomerValue=("Monetary","mean"))
summary["CustomerShare"] = summary.Customers / len(rfm)
summary["RevenueShare"] = summary.Revenue / rfm.Monetary.sum()
summary.to_csv(out/"segment_summary.csv")
top_n = int(-(-len(rfm)*22//100))
metrics = {"RawRows":len(raw),"CleanRows":len(valid),"Customers":len(rfm),"GrossRevenue":rfm.Monetary.sum(),"ChurnProxy":rfm.Churned.mean(),"Top22PctRevenueShare":rfm.Monetary.nlargest(top_n).sum()/rfm.Monetary.sum()}
pd.Series(metrics).to_csv(out/"kpis.csv",header=["Value"])
valid["Month"] = valid.InvoiceDate.dt.to_period("M").astype(str)
valid.groupby(["Month","Country"]).agg(Revenue=("Revenue","sum"),Orders=("Invoice","nunique")).to_csv(out/"monthly_market_summary.csv")
# Illustrative revenue opportunity: reactivated customers x historical average order value.
aov = valid.Revenue.sum()/valid.Invoice.nunique()
n = int(rfm.Churned.sum())
pd.DataFrame([{"ReactivationRate":p,"ExpectedCustomers":n*p,"IncrementalGrossRevenueGBP":n*p*aov} for p in [.05,.10,.15]]).to_csv(out/"retention_scenarios.csv",index=False)
print(metrics)
