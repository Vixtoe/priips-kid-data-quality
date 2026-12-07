# Known Gaps and Next Quality Rules

## Current Findings Across `IE00BF2B0K52` and `IE00BF7MPY22` (41 / 41 Schema Fields)

### 1. What Passed (`pass` and `not_applicable`)
* **Overall Counts (`195` pass, `6` not_applicable, `0` unmapped):**
  * `completeness`: `73` `pass`, `3` `fail`, `6` `not_applicable`, `0` `unmapped`.
  * `validity_format`: `40` `pass` (including range, format, date, chronology, and cost-reconciliation checks), `0` `fail`, `2` `warning`.
  * `mapping_coverage`: `82` `pass` (`41` fields × `2` funds), `0` `unmapped`.
* **Not Applicable (`6` total):**
  * `IE00BF2B0K52` (`3`): `complexity_warning_text`, `nav_termination_threshold_amount`, and `fixed_income_metrics` (equity ETF without complexity warning or NAV termination threshold, and fixed-income metrics do not apply to equity funds).
  * `IE00BF7MPY22` (`3`): `umbrella_registration_number`, `product_availability_summary`, and `minimum_holding_period_years` (not stated as standalone values in the Vanguard KID).

### 2. What Failed or Triggered Warnings (`fail` / `warning` — `5` total issues)
* **Missing Fields (`completeness` = `fail`, `issue_type` = `missing_field` — `3` total, all on `IE00BF7MPY22`):**
  * `sfdr_classification`: not stated in the Vanguard KID text.
  * `base_currency_code`: not stated as a standalone base currency label in the Vanguard KID text (though amounts are denominated in USD).
  * `fixed_income_metrics`: `IE00BF7MPY22` is a fixed-income bond fund, but no standalone numerical duration/YTM/credit-score figure is printed in the KID text.
* **Cross-KID Format Inconsistency (`validity_format` = `warning`, `issue_type` = `inconsistent_format` — `2` warning rows across the `2` funds):**
  * `scenario_historical_period` uses `October 2017 - October 2022` (`MONTH_YEAR_RANGE`) for `IE00BF2B0K52` versus `2020 - 2023` (`YEAR_RANGE`) for `IE00BF7MPY22`. Both pass chronological ordering (`start <= end`), and the rule logs one warning row per fund (`2` rows total).

### 3. Completed Upgrades in This Iteration
* **Full 41-Field Coverage (`0` unmapped):** Expanded from 18 to all 41 target schema fields.
* **Cost Reconciliation Check:** Verifies `ongoing_management_cost_pct + transaction_cost_pct` against `reduction_in_yield_pct` within a `0.10%` rounding tolerance (`0.30% + 0.23% = 0.53%` vs. `0.5%` on `IE00BF2B0K52`; `0.20% + 0.21% = 0.41%` vs. `0.4%` on `IE00BF7MPY22`).
* **Scenario Chronology Check:** Parses start and end years from `scenario_historical_period` and checks `start_year <= end_year`.
* **Lineage Metadata & External Input Support:** Added `source_document_id`, `kid_language`, `extracted_at_utc`, and `asset_class` to records, plus `--input-file` (`.json` or `.csv`) and `--output-dir` CLI arguments.

---

## Remaining Follow-Ups & Stakeholder Check-Ins

### Optional Next Steps
1. **Automated PDF/Text Ingestion:** Parse raw KID text/tables directly instead of maintaining normalized values in Python/JSON/CSV.
2. **Automated Unit Tests:** Add `pytest` or `unittest` tests covering boundary values, invalid dates, chronology failures, cost-reconciliation mismatches, and CSV/JSON loading.

### Data Steward & Product Owner Check-Ins
* **Regulatory & Data Steward (`sfdr_classification` & `base_currency_code` on `IE00BF7MPY22`):** Confirm whether missing KID fields should be enriched from fund master data or reported strictly as KID disclosure gaps.
* **Product Owner (`fixed_income_metrics` & conditional fields):** Confirm whether bond funds without standalone duration/YTM figures in the KID should be marked `not_applicable` or kept as `fail` until extracted from supplements/prospectuses.
* **Data Engineering Lead (`scenario_historical_period` standardization):** Decide whether downstream consumers expect raw period text alongside parsed start/end fields.