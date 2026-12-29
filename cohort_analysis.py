import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("synthetic_sales.csv", parse_dates=["visit_date"])

df["cohort"] = df.groupby("customer_id")["visit_date"].transform("min").dt.to_period("M")
df["visit_month"] = df["visit_date"].dt.to_period("M")

df["period"] = (
    (df["visit_month"].dt.year - df["cohort"].dt.year) * 12
    + df["visit_month"].dt.month
    - df["cohort"].dt.month
)

# Уникальные пары клиент-период
active = df[["customer_id", "cohort", "period"]].drop_duplicates()

# Определяем последний месяц в данных
last_month = df["visit_month"].max()
cohorts = active["cohort"].unique()
rows = []

for c in cohorts:
    sub = active[active["cohort"] == c]
    cohort_size = sub["customer_id"].nunique()
    max_observed = (last_month.year - c.year) * 12 + (last_month.month - c.month)
    for p in range(max_observed + 1):
        returned = sub[sub["period"] == p]["customer_id"].nunique()
        rows.append({"cohort": c, "period": p, "retention": round(returned / cohort_size, 3)})

retention = pd.DataFrame(rows).pivot(index="cohort", columns="period", values="retention")

print(retention)
retention.to_csv("retention_table.csv")

plt.figure(figsize=(10, 6))
plt.imshow(retention, cmap="YlGn", aspect="auto", vmin=0.2, vmax=0.6)
plt.colorbar(label="Retention")
plt.xticks(range(len(retention.columns)), retention.columns)
plt.yticks(range(len(retention.index)), retention.index)
plt.xlabel("Период (месяцы)")
plt.ylabel("Когорта")
plt.title("Retention по когортам")
for i in range(len(retention.index)):
    for j in range(len(retention.columns)):
        val = retention.iloc[i, j]
        if pd.notna(val):
           plt.text(j, i, f"{val:.0%}", ha="center", va="center", fontsize=9,
         color="white" if val > 0.45 else "black")
plt.tight_layout()
plt.savefig("retention_plot.png")
plt.show()