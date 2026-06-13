# Personal Expense Analytics
# Intern: Bhumi Bhumi
# Project: Personal Expense Analytics

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np
import os

# ── 0. Setup ──────────────────────────────────────────────────────────────────
os.makedirs("screenshots", exist_ok=True)
plt.rcParams.update({"figure.facecolor": "white", "axes.facecolor": "#f9f9f9",
                     "font.family": "DejaVu Sans", "axes.grid": True,
                     "grid.alpha": 0.3, "axes.spines.top": False,
                     "axes.spines.right": False})

# ── 1. Load & clean data ───────────────────────────────────────────────────────
df = pd.read_csv("expenses.csv")
df["Date"] = pd.to_datetime(df["Date"])
df["Month"] = df["Date"].dt.strftime("%b %Y")
df["Month_num"] = df["Date"].dt.to_period("M")

# Check for nulls
print("=== Data Overview ===")
print(df.info())
print("\nNull values:", df.isnull().sum().sum())
print("\nTotal Records:", len(df))
print("Date range:", df["Date"].min().date(), "→", df["Date"].max().date())
print(f"Total Spending: ₹{df['Amount'].sum():,.0f}")

# ── 2. Chart 1 — Category-wise spending (Pie chart) ───────────────────────────
cat_spend = df.groupby("Category")["Amount"].sum().sort_values(ascending=False)

fig, ax = plt.subplots(figsize=(8, 6))
colors = ["#4C72B0","#DD8452","#55A868","#C44E52","#8172B3","#937860","#DA8BC3","#8C8C8C"]
wedges, texts, autotexts = ax.pie(
    cat_spend, labels=cat_spend.index, autopct="%1.1f%%",
    colors=colors, startangle=140, pctdistance=0.82,
    wedgeprops={"edgecolor": "white", "linewidth": 2})
for t in autotexts:
    t.set_fontsize(9)
ax.set_title("Spending by Category (Jan–Apr 2024)", fontsize=14, fontweight="bold", pad=20)
plt.tight_layout()
plt.savefig("screenshots/01_category_pie.png", dpi=150, bbox_inches="tight")
plt.close()
print("\n✓ Chart 1 saved: Category Pie Chart")

# ── 3. Chart 2 — Monthly spending trend (Line + Bar) ──────────────────────────
monthly = df.groupby("Month_num")["Amount"].sum().reset_index()
monthly["Month_label"] = monthly["Month_num"].dt.strftime("%b %Y")

fig, ax = plt.subplots(figsize=(9, 5))
bars = ax.bar(monthly["Month_label"], monthly["Amount"],
              color="#4C72B0", alpha=0.7, width=0.5)
ax.plot(monthly["Month_label"], monthly["Amount"],
        color="#C44E52", marker="o", linewidth=2.5, markersize=8, label="Trend")
for bar, val in zip(bars, monthly["Amount"]):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 50,
            f"₹{val:,.0f}", ha="center", va="bottom", fontsize=10, fontweight="bold")
ax.set_title("Monthly Total Spending (Jan–Apr 2024)", fontsize=14, fontweight="bold")
ax.set_xlabel("Month", fontsize=11)
ax.set_ylabel("Amount Spent (₹)", fontsize=11)
ax.legend()
plt.tight_layout()
plt.savefig("screenshots/02_monthly_trend.png", dpi=150, bbox_inches="tight")
plt.close()
print("✓ Chart 2 saved: Monthly Trend")

# ── 4. Chart 3 — Top 5 spending categories bar chart ─────────────────────────
top5 = cat_spend.head(5)

fig, ax = plt.subplots(figsize=(8, 5))
bars = ax.barh(top5.index[::-1], top5.values[::-1],
               color=colors[:5][::-1], edgecolor="white", linewidth=1.5)
for bar, val in zip(bars, top5.values[::-1]):
    ax.text(bar.get_width() + 50, bar.get_y() + bar.get_height()/2,
            f"₹{val:,.0f}", va="center", fontsize=10, fontweight="bold")
ax.set_title("Top 5 Spending Categories", fontsize=14, fontweight="bold")
ax.set_xlabel("Total Amount (₹)", fontsize=11)
ax.set_xlim(0, top5.max() * 1.2)
plt.tight_layout()
plt.savefig("screenshots/03_top5_categories.png", dpi=150, bbox_inches="tight")
plt.close()
print("✓ Chart 3 saved: Top 5 Categories")

# ── 5. Chart 4 — Payment method distribution ─────────────────────────────────
pay_counts = df["Payment_Method"].value_counts()
pay_amount = df.groupby("Payment_Method")["Amount"].sum()

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 5))
pay_colors = ["#55A868", "#4C72B0", "#DD8452"]
ax1.pie(pay_counts, labels=pay_counts.index, autopct="%1.1f%%",
        colors=pay_colors, startangle=90,
        wedgeprops={"edgecolor": "white", "linewidth": 2})
ax1.set_title("Transactions by\nPayment Method", fontsize=12, fontweight="bold")

ax2.bar(pay_amount.index, pay_amount.values, color=pay_colors, edgecolor="white", linewidth=1.5)
for i, (cat, val) in enumerate(pay_amount.items()):
    ax2.text(i, val + 100, f"₹{val:,.0f}", ha="center", fontsize=10, fontweight="bold")
ax2.set_title("Amount by\nPayment Method", fontsize=12, fontweight="bold")
ax2.set_ylabel("Total Amount (₹)", fontsize=11)
plt.suptitle("Payment Method Analysis", fontsize=14, fontweight="bold", y=1.02)
plt.tight_layout()
plt.savefig("screenshots/04_payment_methods.png", dpi=150, bbox_inches="tight")
plt.close()
print("✓ Chart 4 saved: Payment Methods")

# ── 6. Summary statistics ─────────────────────────────────────────────────────
print("\n=== Summary Statistics ===")
print(f"Total Spending     : ₹{df['Amount'].sum():,.0f}")
print(f"Avg per transaction: ₹{df['Amount'].mean():,.0f}")
print(f"Highest transaction: ₹{df['Amount'].max():,.0f} ({df.loc[df['Amount'].idxmax(), 'Description']})")
print(f"Top category       : {cat_spend.idxmax()} (₹{cat_spend.max():,.0f})")
print(f"Most used payment  : {pay_counts.idxmax()} ({pay_counts.max()} transactions)")
print("\n✅ All charts saved to screenshots/ folder!")
