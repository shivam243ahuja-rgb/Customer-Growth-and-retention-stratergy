# Customer Growth & Retention Strategy

## Business objective
Identify high-value customer segments, quantify revenue concentration and inactivity risk, and develop targeted retention initiatives for an anonymised online retailer.

## Analytical approach
- SQL: transaction validation, cleaning and exploratory analysis.
- Python: recency, frequency and monetary (RFM) scoring, customer segmentation and churn diagnostics.
- Power BI: executive reporting, segment performance and revenue trends.
- Strategy: customer prioritisation, retention interventions and incremental revenue scenarios.

## Repository
| Resource | Purpose |
|---|---|
| [Dataset](data/README.md) | Original licensed Online Retail II data and import instructions |
| [SQL](analysis/retail_analysis.sql) | Cleaning and commercial diagnostics |
| [Python](analysis/rfm_analysis.py) | Reproducible segmentation and scenario analysis |
| [DAX](analysis/dax_measures.md) | Dashboard measures |
| [Retention strategy](strategy/retention_strategy.md) | Segment-level interventions and evaluation |
| [Dashboard](dashboard/README.md) | Report specification |
| [Dependencies](requirements.txt) | Python environment |

## Measurement
Churn is a snapshot-based proxy defined as at least 90 days without a qualifying purchase, not confirmed customer attrition. Revenue is gross positive completed sales in GBP, excluding cancellations and returns; it is not net profit. Segmentation and churn figures depend on cleaning and scoring conventions.

Run the supplied scripts against the dataset to generate customer-level results and validate the findings. Dashboard and final numerical results are separate deliverables.

Dataset: Online Retail II, Daqing Chen, UCI Machine Learning Repository, CC BY 4.0, https://doi.org/10.24432/C5CG6D. Independent analysis templates; the educational RFM project at https://github.com/the-mansi-goel/IKEA informed the project scope. No third-party dashboard or code is reproduced.
