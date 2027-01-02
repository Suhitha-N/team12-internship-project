# Design Document — Kotgarh Hills Apple Growers Society (Azadpur vs. Parala Mandi Analysis)

- **Client:** Nisha Thakur, Manager — Kotgarh Hills Apple Growers Society
- **Status:** Draft — Pending Client Approval
- **Sent to Client Date:** 2026-12-15
- **Build Gate:** Build work past the first data slice is paused until client approval or written OK is received.

## Data flow
- **Input files:** Annual sale pattis (`Client documents` — Azadpur & Parala commission agent sale bills) and Agmarknet daily mandi price & arrival datasets (`agmarknet_prices.csv`). *(Update with exact filenames from brief Description if specified)*
- **Cleaning steps:** Extract and digitize fields from patti records (date, mandi, apple variety/grade, box count/weight, gross rate, commission, freight, and mandi charges), standardize mandi names (`Azadpur`, `Parala`), normalize units to per-kg and per-box equivalents, align date formats (`YYYY-MM-DD`), deduplicate entries, and reconcile patti realizations against Agmarknet benchmark prices.
- **Output tables:** `fact_patti_sales`, `fact_agmarknet_prices`, `mart_mandi_comparison`

## Tables
| Table Name | Grain | Primary / Foreign Keys | Key Columns |
| :--- | :--- | :--- | :--- |
| `fact_patti_sales` | One row per patti line item (lot/grade sold) | PK: `patti_line_id` | `patti_id`, `sale_date`, `mandi_name`, `grower_id`, `apple_variety`, `grade`, `boxes_sold`, `net_weight_kg`, `gross_sale_amount`, `commission_fee`, `freight_cost`, `other_deductions`, `net_payout_amount` |
| `fact_agmarknet_prices` | One row per mandi, date, and variety/grade | PK: `mandi_name`, `arrival_date`, `variety`, `grade` | `mandi_name`, `arrival_date`, `variety`, `grade`, `min_price_quintal`, `max_price_quintal`, `modal_price_quintal`, `arrivals_tonnes` |
| `mart_mandi_comparison` | One row per mandi, month/week, and apple grade | PK: `mandi_name`, `period_start`, `apple_variety`, `grade` | `mandi_name`, `period_start`, `apple_variety`, `grade`, `total_boxes`, `avg_gross_price_per_kg`, `avg_deduction_per_kg`, `avg_net_realization_per_kg`, `agmarknet_modal_price_per_kg`, `price_spread_vs_agmarknet` |

## Measures
- **Gross Realization per kg:** `SUM(gross_sale_amount) / SUM(net_weight_kg)` — Average selling price per kg before mandi commissions, transport, and handling deductions.
- **Total Cost / Deduction per kg:** `SUM(commission_fee + freight_cost + other_deductions) / SUM(net_weight_kg)` — Total logistics and mandi charges incurred per kg to reach and sell at Azadpur vs. Parala.
- **Net Realization per kg (Grower Take-Home):** `SUM(net_payout_amount) / SUM(net_weight_kg)` — True net return per kg received by the grower after all patti deductions (primary decision metric for Azadpur vs. Parala).
- **Realization Variance vs. Agmarknet Modal Price:** `Avg Gross Realization per kg - (Modal Price per Quintal / 100)` — Measures how closely actual patti sale prices tracked published Agmarknet benchmark rates on the same date.

## Checks
- **Completeness & Uniqueness:** Verify every patti line item has a unique `patti_line_id`, non-null `mandi_name` (`Azadpur` or `Parala`), valid `sale_date`, and positive `boxes_sold` / `net_weight_kg`.
- **Financial Arithmetic Check:** Confirm `gross_sale_amount - (commission_fee + freight_cost + other_deductions) = net_payout_amount` for every patti record within rounding tolerance (`±₹1`).
- **Unit & Grade Consistency:** Ensure box-to-kg conversion weights (e.g., standard 20 kg / 24 kg apple cartons) and apple grade labels (`Royal Delicious`, `Red Delicious`, `AAA/AA/A`) are standardized across both mandis.
- **First Slice Reconciliation:** Reconcile total box count, gross revenue, and net payout from the first data slice of pattis against the raw source documents before advancing past Slice 1.
