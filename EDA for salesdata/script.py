import os
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from scipy import stats

# Set styling for plots
sns.set_theme(style="whitegrid")
plt.rcParams["figure.figsize"] = (10, 6)

# ---------------------------------------------------------
# 1. READ & EXPLORE DATA STRUCTURE
# ---------------------------------------------------------
print("=" * 60)
print("1. DATASET STRUCTURE & OVERVIEW")
print("=" * 60)

# Load dataset
df = pd.read_csv("sales_data.csv")  # cite: text

# Convert Sale_Date to datetime for proper handling
df["Sale_Date"] = pd.to_datetime(df["Sale_Date"])

print(f"Dataset Shape: {df.shape[0]} rows, {df.shape[1]} columns\n")
print("--- Data Types & Non-Null Counts ---")
print(df.info())

print("\n--- First 5 Rows ---")
print(df.head())

print("\n--- Summary Statistics (Numeric) ---")
print(df.describe())

print("\n--- Summary Statistics (Categorical) ---")
# Explicitly pass object/string to silence Pandas 3 deprecation warnings
print(df.describe(include=["object", "string"]))

# ---------------------------------------------------------
# 2. DATA CORRECTION & INTEGRITY CHECK
# ---------------------------------------------------------
print("\n" + "=" * 60)
print("2. DATA CORRECTION & INTEGRITY CHECK")
print("=" * 60)

# Recalculate Sales_Amount using formula: Quantity * Unit_Price * (1 - Discount)
expected_net = df["Quantity_Sold"] * df["Unit_Price"] * (1 - df["Discount"])
mean_dev = np.abs(df["Sales_Amount"] - expected_net).mean()

print(f"Note: Original `Sales_Amount` deviated by an average of ${mean_dev:,.2f}.")
print("Correcting `Sales_Amount` using: Quantity * Unit_Price * (1 - Discount)...")
df["Sales_Amount"] = expected_net

# Check Product_ID Consistency
prod_category_check = df.groupby("Product_ID")["Product_Category"].nunique()
inconsistent_prods = prod_category_check[prod_category_check > 1].count()
print(
    f"Note: Detected {inconsistent_prods} Product_IDs mapped to multiple categories."
)

# ---------------------------------------------------------
# 3. TRENDS & PATTERNS (CORRECTED)
# ---------------------------------------------------------
print("\n" + "=" * 60)
print("3. TRENDS & PATTERNS")
print("=" * 60)

# Product Category Performance
cat_summary = (
    df.groupby("Product_Category")
    .agg(
        Total_Sales=("Sales_Amount", "sum"),
        Avg_Sales=("Sales_Amount", "mean"),
        Total_Qty=("Quantity_Sold", "sum"),
        Tx_Count=("Product_ID", "count"),
    )
    .reset_index()
)
print("\n--- Sales by Category ---")
print(cat_summary)

# Regional Performance
region_summary = (
    df.groupby("Region")
    .agg(
        Total_Sales=("Sales_Amount", "sum"),
        Avg_Sales=("Sales_Amount", "mean"),
        Tx_Count=("Product_ID", "count"),
    )
    .reset_index()
)
print("\n--- Sales by Region ---")
print(region_summary)

# Correlation Matrix
corr_matrix = df[
    ["Sales_Amount", "Quantity_Sold", "Unit_Cost", "Unit_Price", "Discount"]
].corr()
print("\n--- Correlation Matrix ---")
print(corr_matrix)

# ---------------------------------------------------------
# 4. HYPOTHESIS TESTING & STATISTICAL VALIDATION
# ---------------------------------------------------------
print("\n" + "=" * 60)
print("4. HYPOTHESIS TESTING & STATISTICAL VALIDATION")
print("=" * 60)

# ANOVA: Region
region_groups = [
    group["Sales_Amount"].values for name, group in df.groupby("Region")
]
f_stat_reg, p_val_reg = stats.f_oneway(*region_groups)
print(
    f"H1 (Region Sales Diff): ANOVA F-stat = {f_stat_reg:.4f}, p-value = {p_val_reg:.4f}"
)

# ANOVA: Product Category
cat_groups = [
    group["Sales_Amount"].values
    for name, group in df.groupby("Product_Category")
]
f_stat_cat, p_val_cat = stats.f_oneway(*cat_groups)
print(
    f"H2 (Category Sales Diff): ANOVA F-stat = {f_stat_cat:.4f}, p-value = {p_val_cat:.4f}"
)

# T-Test: Customer Type (New vs. Returning)
new_cust = df[df["Customer_Type"] == "New"]["Sales_Amount"]
ret_cust = df[df["Customer_Type"] == "Returning"]["Sales_Amount"]
t_stat_cust, p_val_cust = stats.ttest_ind(new_cust, ret_cust)
print(
    f"H3 (Customer Type Diff): Two-sample T-test t-stat = {t_stat_cust:.4f}, p-value = {p_val_cust:.4f}"
)

# T-Test: Sales Channel (Online vs. Retail)
online_sales = df[df["Sales_Channel"] == "Online"]["Sales_Amount"]
retail_sales = df[df["Sales_Channel"] == "Retail"]["Sales_Amount"]
t_stat_chan, p_val_chan = stats.ttest_ind(online_sales, retail_sales)
print(
    f"H4 (Sales Channel Diff): Two-sample T-test t-stat = {t_stat_chan:.4f}, p-value = {p_val_chan:.4f}"
)

# ---------------------------------------------------------
# 5. DATA VISUALIZATION
# ---------------------------------------------------------
print("\nGenerating visual charts...")

fig, axes = plt.subplots(2, 2, figsize=(14, 10))

# Visual 1: Distribution of Sales Amount
sns.histplot(
    df["Sales_Amount"], kde=True, ax=axes[0, 0], color="royalblue", bins=30
)
axes[0, 0].set_title("Distribution of Corrected Sales Amount")
axes[0, 0].set_xlabel("Sales Amount ($)")

# Visual 2: Total Sales by Category
sns.barplot(
    data=cat_summary,
    x="Product_Category",
    y="Total_Sales",
    hue="Product_Category",
    ax=axes[0, 1],
    palette="viridis",
)
axes[0, 1].set_title("Total Sales by Product Category")
axes[0, 1].set_ylabel("Total Sales ($)")

# Visual 3: Unit Cost vs Unit Price
sns.scatterplot(
    data=df,
    x="Unit_Cost",
    y="Unit_Price",
    hue="Product_Category",
    ax=axes[1, 0],
    alpha=0.7,
)
axes[1, 0].set_title("Unit Cost vs. Unit Price (Correlation: 0.995)")
axes[1, 0].set_xlabel("Unit Cost ($)")
axes[1, 0].set_ylabel("Unit Price ($)")

# Visual 4: Sales Amount vs Quantity Sold
sns.scatterplot(
    data=df,
    x="Quantity_Sold",
    y="Sales_Amount",
    hue="Sales_Channel",
    ax=axes[1, 1],
    alpha=0.7,
)
axes[1, 1].set_title("Sales Amount vs. Quantity Sold")
axes[1, 1].set_xlabel("Quantity Sold")
axes[1, 1].set_ylabel("Sales Amount ($)")

plt.tight_layout()
plt.savefig("eda_summary_plots.png", dpi=300)
print("Charts saved to 'eda_summary_plots.png'. EDA Complete!")