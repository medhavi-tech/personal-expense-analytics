import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "personal_expenses.csv"
OUTPUT_DIR = BASE_DIR / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)

df = pd.read_csv(DATA_FILE, parse_dates=["Date"])
df["Month"] = df["Date"].dt.to_period("M").astype(str)

category_spending = df.groupby("Category")["Amount_INR"].sum().sort_values(ascending=False)
monthly_spending = df.groupby("Month")["Amount_INR"].sum()
top_expenses = df.groupby("Description")["Amount_INR"].sum().sort_values(ascending=False).head(5)

plt.figure(figsize=(9,5))
plt.bar(category_spending.index, category_spending.values)
plt.title("Spending by Category")
plt.xlabel("Category"); plt.ylabel("Expense (INR)")
plt.xticks(rotation=30); plt.tight_layout()
plt.savefig(OUTPUT_DIR / "category_spending.png", dpi=150); plt.close()

plt.figure(figsize=(8,5))
plt.plot(monthly_spending.index, monthly_spending.values, marker="o")
plt.title("Monthly Expense Trend")
plt.xlabel("Month"); plt.ylabel("Expense (INR)")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "monthly_expense_trend.png", dpi=150); plt.close()

plt.figure(figsize=(9,5))
plt.barh(top_expenses.index[::-1], top_expenses.values[::-1])
plt.title("Top 5 Expense Types")
plt.xlabel("Expense (INR)")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "top_expense_types.png", dpi=150); plt.close()

summary = pd.DataFrame({
    "Metric": [
        "Total Expenses", "Average Expense Transaction",
        "Highest Spending Category", "Highest Spending Category Amount",
        "Highest Single Transaction"
    ],
    "Value": [
        f"₹{df['Amount_INR'].sum():,.0f}",
        f"₹{df['Amount_INR'].mean():,.0f}",
        category_spending.index[0],
        f"₹{category_spending.iloc[0]:,.0f}",
        f"₹{df['Amount_INR'].max():,.0f}"
    ]
})
summary.to_csv(OUTPUT_DIR / "summary_metrics.csv", index=False)

print(summary.to_string(index=False))
