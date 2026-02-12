# Transportation Cost Scenario Analysis (Python)

## Project Overview
This project models a simple warehouse-to-customer transportation network and evaluates how different operational scenarios affect total logistics cost.

The model assigns each customer to the lowest-cost warehouse and compares baseline performance with disruption scenarios.

---

## Objectives
- Build a transportation cost model in Python
- Assign customers to the lowest-cost warehouse
- Calculate total network cost
- Evaluate the impact of operational scenarios

---

## Data Structure

### Warehouses
- 3 warehouses
- Each with a fixed shipping capacity

### Customers
- 10 customers
- Each with a monthly demand

### Transportation Cost Matrix
- Unit shipping cost from each warehouse to each customer

---

## Methodology

### 1. Baseline Assignment
Each customer is assigned to the warehouse with the lowest unit transportation cost.

**Baseline total cost:** 2812.50

All warehouses had sufficient capacity.

---

### 2. Scenario 1: Remove Warehouse WH_C
Simulates closure of one facility.

**Total cost:** 3370.00  
**Change vs baseline:** +557.50 (+19.82%)

**Insight:**  
WH_C provides important low-cost coverage in the network.

---

### 3. Scenario 2: Cost Shock on WH_B
Simulates a 25% transportation cost increase from WH_B to selected customers.

**Total cost:** 2868.82  
**Change vs baseline:** +56.32 (+2.00%)

**Insight:**  
The network can partially absorb localized cost increases.

---

## Scenario Comparison

| Scenario | Total Cost | Change vs Baseline |
|---------|-----------|--------------------|
| Baseline | 2812.50 | 0 |
| Remove WH_C | 3370.00 | +557.50 |
| Cost shock on WH_B | 2868.82 | +56.32 |

---

## Tools Used
- Python
- pandas
- numpy
- matplotlib
- Excel

---

## Project Structure
```
transport_cost_analysis/
│
├── data/
│   ├── warehouses.xlsx
│   ├── customers.xlsx
│
├── outputs/
│   ├── baseline_assignment.xlsx
│   ├── baseline_capacity_check.xlsx
│   ├── scenario_summary.xlsx
│   └── scenario_cost_comparison.png
│
├── requirements.txt
├── transport_cost_analysis.py
├── transportation_cost_analysis_report.pdf
└── README.md
```

---

## Key Takeaways
- Warehouse placement significantly affects total logistics cost.
- Removing a key facility can increase costs substantially.
- The network shows moderate resilience to localized cost shocks.
