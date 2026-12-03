import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")

import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker

# ── 1. Load & Prepare ────────────────────────────────────────────────
df = pd.read_csv("MUC01_Retail_Sales_Dataset.csv")
df["date"] = pd.to_datetime(df["date"])
df["weekday"] = df["date"].dt.day_name()

# ── 2. Aggregate by Weekday ──────────────────────────────────────────
day_order = ["Monday", "Tuesday", "Wednesday", "Thursday",
             "Friday", "Saturday", "Sunday"]

summary = (
    df.groupby("weekday")
      .agg(
          total_transactions=("transaction_id", "count"),
          total_revenue=("revenue", "sum"),
      )
      .reindex(day_order, fill_value=0)
)
summary["total_transactions"] = summary["total_transactions"].fillna(0).astype(int)

# ── 3. Print Table ───────────────────────────────────────────────────
print("\n" + "=" * 60)
print("  WEEKDAY-WISE TRANSACTIONS & REVENUE SUMMARY")
print("=" * 60)
print(f"{'Weekday':<12} {'Transactions':>14} {'Revenue (₹)':>18}")
print("-" * 60)
for day, row in summary.iterrows():
    print(f"{day:<12} {int(row['total_transactions']):>14,} {row['total_revenue']:>18,.2f}")
print("-" * 60)
print(f"{'TOTAL':<12} {summary['total_transactions'].sum():>14,} "
      f"{summary['total_revenue'].sum():>18,.2f}")
print("=" * 60)

# ── 4. Visualisation ─────────────────────────────────────────────────
fig, ax1 = plt.subplots(figsize=(12, 6))

colors = ["#4361ee", "#4361ee", "#4361ee", "#4361ee",
          "#f72585", "#f72585", "#f72585"]

# Bar chart – Transactions
bars = ax1.bar(summary.index, summary["total_transactions"],
               color=colors, edgecolor="white", linewidth=0.8,
               width=0.55, zorder=3)
ax1.set_ylabel("Total Transactions", fontsize=12, fontweight="bold",
               color="#4361ee")
ax1.tick_params(axis="y", labelcolor="#4361ee")
ax1.set_xlabel("Weekday", fontsize=12, fontweight="bold")
ax1.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"{x:,.0f}"))

# Add value labels on bars
for bar in bars:
    height = bar.get_height()
    ax1.text(bar.get_x() + bar.get_width() / 2, height + 200,
             f"{height:,.0f}", ha="center", va="bottom",
             fontsize=9, fontweight="bold", color="#333")

# Line chart – Revenue (secondary axis)
ax2 = ax1.twinx()
ax2.plot(summary.index, summary["total_revenue"] / 1e6,
         color="#f72585", marker="o", markersize=8,
         linewidth=2.5, zorder=4, label="Revenue (₹ Millions)")
ax2.set_ylabel("Total Revenue (₹ Millions)", fontsize=12,
               fontweight="bold", color="#f72585")
ax2.tick_params(axis="y", labelcolor="#f72585")

# Add revenue labels on line
for i, val in enumerate(summary["total_revenue"] / 1e6):
    ax2.annotate(f"₹{val:.1f}M",
                 xy=(i, val), xytext=(0, 12),
                 textcoords="offset points", ha="center",
                 fontsize=9, fontweight="bold", color="#f72585")

# Styling
ax1.set_title("Weekday-wise Transactions & Revenue",
              fontsize=16, fontweight="bold", pad=20)
ax1.grid(axis="y", linestyle="--", alpha=0.3, zorder=0)
ax1.set_axisbelow(True)
fig.tight_layout()
plt.savefig("weekday_analysis.png", dpi=150, bbox_inches="tight")
plt.close(fig)

print("\n✅ Chart saved as 'weekday_analysis.png'")
