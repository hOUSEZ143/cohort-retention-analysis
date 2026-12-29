import pandas as pd
import numpy as np
from datetime import datetime, timedelta

np.random.seed(42)

n_customers = 500
start_date = datetime(2026, 1, 1)
end_date = datetime(2026, 6, 30)

rows = []

for customer_id in range(1, n_customers + 1):
    first_visit = start_date + timedelta(
        days=np.random.randint(0, (end_date - start_date).days + 1)
    )
    rows.append({
        "customer_id": customer_id,
        "visit_date": first_visit.date()
    })

    month_start = first_visit.replace(day=1)
    k = 1
    while True:
        next_month = (month_start + pd.DateOffset(months=k)).to_pydatetime()
        if next_month > end_date:
            break
        p_return = 0.5 * (0.85 ** (k - 1))
        if np.random.rand() < p_return:
            month_end = min(
                (month_start + pd.DateOffset(months=k + 1)).to_pydatetime() - timedelta(days=1),
                end_date
            )
            days_in = (month_end - next_month).days + 1
            visit_date = next_month + timedelta(days=np.random.randint(0, max(days_in, 1)))
            rows.append({
                "customer_id": customer_id,
                "visit_date": visit_date.date()
            })
        k += 1

df = pd.DataFrame(rows)
df.to_csv("synthetic_sales.csv", index=False)

print(f"Строк: {len(df)}")
print(f"Клиентов: {df['customer_id'].nunique()}")
print(f"Первая дата: {df['visit_date'].min()}")
print(f"Последняя дата: {df['visit_date'].max()}")