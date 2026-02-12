import pandas as pd
import numpy as np
from pathlib import Path
import matplotlib.pyplot as plt

np.random.seed(42)

OUT_DIR = Path("data")
OUT_DIR.mkdir(parents=True, exist_ok=True)

# defining warehouses
warehouses = pd.DataFrame({
    "warehouse": ["WH_A", "WH_B", "WH_C"],
    "capacity": [2500, 3000, 2000]   # shipping capacity (unit)
})

# defining customers
customers = pd.DataFrame({
    "customer": [f"C_{i:02d}" for i in range(1, 11)],
    "demand": np.random.randint(150, 450, size=10)  # demand per customer (unit)
})

# shipping cost matrix (cost per unit) from each warehouse to each customer
rows = []
for wh in warehouses["warehouse"]:
    for c in customers["customer"]:
        cost = np.random.uniform(0.8, 2.5)  # shipping cost per unit
        rows.append({"warehouse": wh, "customer": c, "cost_per_unit": round(cost, 2)})

costs = pd.DataFrame(rows)

# save
warehouses.to_excel(OUT_DIR / "warehouses.xlsx", index=False)
customers.to_excel(OUT_DIR / "customers.xlsx", index=False)
costs.to_excel(OUT_DIR / "transport_costs.xlsx", index=False)

print("Saved files to:", OUT_DIR.resolve())
warehouses, customers.head(), costs.head()

# ---------------------------------------------------------------------



DATA_DIR = Path("data")
OUT_DIR = Path("outputs")
OUT_DIR.mkdir(parents=True, exist_ok=True)

warehouses = pd.read_excel(DATA_DIR / "warehouses.xlsx")
customers  = pd.read_excel(DATA_DIR / "customers.xlsx")
costs      = pd.read_excel(DATA_DIR / "transport_costs.xlsx")

# choosing the cheapest warehouse for each customer
idx = costs.groupby("customer")["cost_per_unit"].idxmin()
assign = costs.loc[idx].merge(customers, on="customer", how="left")

assign["ship_cost"] = assign["demand"] * assign["cost_per_unit"]
baseline_total_cost = assign["ship_cost"].sum()

# warehouse capacity check
usage = (
    assign.groupby("warehouse", as_index=False)["demand"]
    .sum()
    .rename(columns={"demand": "used_capacity"})
)

usage = usage.merge(warehouses, on="warehouse", how="left")
usage["capacity_gap"] = usage["capacity"] - usage["used_capacity"]

# saving outputs
assign.to_excel(OUT_DIR / "baseline_assignment.xlsx", index=False)
usage.to_excel(OUT_DIR / "baseline_capacity_check.xlsx", index=False)

print("Baseline total cost:", round(baseline_total_cost, 2))
print("\nCapacity check:\n", usage)


# ---------------------------------------------------------------------


# Scenario: remove warehouse WH_C

scenario_costs = costs[costs["warehouse"] != "WH_C"].copy()

# choosing the cheapest warehouse (without WH_C)
idx_s = scenario_costs.groupby("customer")["cost_per_unit"].idxmin()
assign_s = scenario_costs.loc[idx_s].merge(customers, on="customer", how="left")

assign_s["ship_cost"] = assign_s["demand"] * assign_s["cost_per_unit"]
scenario_total_cost = assign_s["ship_cost"].sum()

# saving outputs
assign_s.to_excel(OUT_DIR / "scenario_no_WH_C_assignment.xlsx", index=False)

print("\nScenario (without WH_C) total cost:", round(scenario_total_cost, 2))

# comparison with baseline
cost_change = scenario_total_cost - baseline_total_cost
print("Cost difference vs baseline:", round(cost_change, 2))



# ----------------------------------------------------------------------




# Scenario: cost shock on WH_B to selected customers (+25%)

shock_customers = ["C_03", "C_07", "C_10"]
shock_rate = 0.25

shock_costs = costs.copy()

mask = (shock_costs["warehouse"] == "WH_B") & (shock_costs["customer"].isin(shock_customers))
shock_costs.loc[mask, "cost_per_unit"] = shock_costs.loc[mask, "cost_per_unit"] * (1 + shock_rate)

# choosing the cheapest warehouse with new costs
idx_sh = shock_costs.groupby("customer")["cost_per_unit"].idxmin()
assign_sh = shock_costs.loc[idx_sh].merge(customers, on="customer", how="left")

assign_sh["ship_cost"] = assign_sh["demand"] * assign_sh["cost_per_unit"]
shock_total_cost = assign_sh["ship_cost"].sum()

assign_sh.to_excel(OUT_DIR / "scenario_cost_shock_assignment.xlsx", index=False)

print("\nScenario (cost shock on WH_B) total cost:", round(shock_total_cost, 2))
print("Cost difference vs baseline:", round(shock_total_cost - baseline_total_cost, 2))


# ---------------------------------------------------------------------------





# creating a scenario summary table
summary = pd.DataFrame({
    "scenario": ["Baseline", "Remove WH_C", "Cost shock on WH_B"],
    "total_cost": [baseline_total_cost, scenario_total_cost, shock_total_cost]
})

summary["difference_vs_baseline"] = summary["total_cost"] - baseline_total_cost
summary["pct_change_vs_baseline"] = (summary["difference_vs_baseline"] / baseline_total_cost) * 100

# rounding
summary = summary.round({"total_cost": 2, "difference_vs_baseline": 2, "pct_change_vs_baseline": 2})

# saving
summary.to_excel(OUT_DIR / "scenario_summary.xlsx", index=False)
print("\nScenario Summary:\n", summary)

# total cost comparison chart
plt.figure(figsize=(8, 4.5))
plt.bar(summary["scenario"], summary["total_cost"])
plt.title("Total Transportation Cost — Baseline vs Scenarios")
plt.xlabel("Scenario")
plt.ylabel("Total Cost")
plt.xticks(rotation=20, ha="right")
plt.tight_layout()
plt.savefig(OUT_DIR / "scenario_cost_comparison.png", dpi=200)
plt.close()

print("Saved: scenario_summary.xlsx and scenario_cost_comparison.png")

