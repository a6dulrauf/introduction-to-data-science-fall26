import sqlite3
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

conn = sqlite3.connect("shop.db")

# SQL does the joining and the summing
sql = """
SELECT cu.city, cu.segment, COUNT(*) AS orders, SUM(o.total_amount) AS revenue
FROM orders AS o
INNER JOIN customers AS cu ON cu.customer_id = o.customer_id
WHERE o.status = 'delivered'
GROUP BY cu.city, cu.segment
"""
df = pd.read_sql_query(sql, conn)
print(df)

# Pandas reshapes
pivot = df.pivot_table(index="city", columns="segment", values="revenue", aggfunc="sum")
pivot["total"] = pivot.sum(axis=1)
pivot = pivot.sort_values("total", ascending=False)
print(pivot.round(0))

# Chart with a title that states the finding
share = pivot["total"].iloc[0] / pivot["total"].sum()
top_city = pivot.index[0]
fig, ax = plt.subplots(figsize=(8, 4.5))
(pivot[["Regular", "Premium"]] / 1e6).plot(kind="bar", stacked=True, ax=ax, color=["#2a6f97", "#d9661f"])
ax.set_title(f"{top_city} brings {share:.0%} of delivered revenue")
ax.set_xlabel("City")
ax.set_ylabel("Revenue (million PKR)")
ax.tick_params(axis="x", rotation=0)
fig.tight_layout()
fig.savefig("city_revenue.png", dpi=150)
print("saved city_revenue.png")
conn.close()
