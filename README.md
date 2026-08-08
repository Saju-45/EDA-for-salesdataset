# Exploratory Data Analysis (EDA) & Data Integrity Analysis on Sales Data

This repository contains a comprehensive Exploratory Data Analysis (EDA) and statistical validation workflow on a sales dataset containing 1,000 transaction records across 14 variables. 

The project identifies major upstream data quality anomalies, applies mathematical corrections to revenue metrics, tests key business hypotheses, and provides data governance recommendations.

---

## 📌 Project Overview & Key Findings

* **Total Corrected Revenue:** **$59,686,173.28** across 1,000 transactions.
* **Data Discrepancy Correction:** Identified an upstream calculation error where original `Sales_Amount` values deviated by an average of **$55,027.78 per transaction**. Corrected using:
  $$\text{Sales\_Amount\_Corrected} = \text{Quantity\_Sold} \times \text{Unit\_Price} \times (1 - \text{Discount})$$
* **Statistical Performance:**
  * **Regions & Categories:** ANOVA testing showed no statistically significant performance difference across sales regions ($p = 0.75$) or product categories ($p = 0.70$).
  * **Channels & Customer Types:** Two-sample t-tests confirmed performance was uniform across Online vs. Retail ($p = 0.14$) and New vs. Returning customers ($p = 0.17$).
* **Data Anomaly Detected:** 100 `Product_ID` entries were found mapped inconsistently to multiple distinct product categories and unit costs, pointing to missing relational integrity in the database.

---

## 📊 Summary Figures

| Product Category | Total Revenue | Average Revenue | Total Units Sold | Transaction Count |
| :--- | :--- | :--- | :--- | :--- |
| **Clothing** | $16,360,840.00 | $61,047.93 | 6,922 | 268 |
| **Furniture** | $15,363,780.00 | $59,091.45 | 6,729 | 260 |
| **Electronics** | $15,153,230.00 | $61,598.48 | 6,096 | 246 |
| **Food** | $12,808,330.00 | $56,674.01 | 5,608 | 226 |

---

## 🛠️ Requirements & Installation

### Prerequisites
* Python 3.9+
* Required libraries listed in `requirements.txt`

### Setup Instructions

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/your-username/sales-data-eda.git](https://github.com/your-username/sales-data-eda.git)
   cd sales-data-eda
