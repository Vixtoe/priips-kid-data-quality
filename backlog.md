# Jira-Style Backlog

### US-01: Extract and Load Dual-Fund KID Field Records
- **Story:** As a **data engineer**, I want **to load extracted fields from both the equity and bond KIDs into a structured pipeline**, so that **both documents can be processed through a single 41-field validation workflow**.
- **Acceptance Criteria:**
  - Both `IE00BF2B0K52` (Franklin EM Multi-Factor Equity UCITS ETF) and `IE00BF7MPY22` (Vanguard Global Credit Bond Fund) are loaded with all 41 target schema fields plus lineage metadata (`source_document_id`, `kid_language`, `extracted_at_utc`, `asset_class`).
  - Values preserve source fidelity without fabricating unstated KID disclosures.
- **Status:** **Done**

### US-02: Detect Missing or Unfound KID Fields and Asset-Class Applicability
- **Story:** As a **regulatory reporting intern**, I want **the validation script to separate missing disclosures from structurally non-applicable fields**, so that **incomplete disclosures are surfaced without false positives**.
- **Acceptance Criteria:**
  - Missing/unstated fields (`sfdr_classification`, `base_currency_code`, and `fixed_income_metrics` on `IE00BF7MPY22`) are flagged as `fail` under `completeness`.
  - Structurally non-applicable or unstated conditional fields (`complexity_warning_text`, `nav_termination_threshold_amount`, and `fixed_income_metrics` on `IE00BF2B0K52`; `umbrella_registration_number`, `product_availability_summary`, and `minimum_holding_period_years` on `IE00BF7MPY22`) are recorded as `not_applicable`.
- **Status:** **Done**

### US-03: Validate Field Ranges, Formats, Chronology, and Cost Reconciliation
- **Story:** As a **data quality engineer**, I want **populated fields checked against format, range, chronology, and cost reconciliation rules**, so that **invalid data or cost discrepancies are caught automatically**.
- **Acceptance Criteria:**
  - Checks validate ISIN format, `DD/MM/YYYY` production dates, `SRI` in `1..7`, holding periods, monetary amounts, percentage bounds, and scenario period chronology (`start <= end`).
  - Cost reconciliation checks `ongoing_management_cost_pct + transaction_cost_pct` against `reduction_in_yield_pct` within a `0.10%` rounding tolerance.
- **Status:** **Done**

### US-04: Flag Cross-Document Format Inconsistencies
- **Story:** As a **data product analyst**, I want **the script to compare field patterns across the equity and bond KIDs**, so that **formatting differences—such as `October 2017 - October 2022` versus `2020 - 2023`—are flagged as warnings**.
- **Acceptance Criteria:**
  - Cross-KID comparison detects differing `scenario_historical_period` formats (`MONTH_YEAR_RANGE` vs. `YEAR_RANGE`) and logs `warning` findings with both patterns.
- **Status:** **Done**

### US-05: Generate Console Summary and Export JSON/CSV/Markdown Reports
- **Story:** As a **product manager**, I want **console output and exported JSON, CSV, and Markdown reports**, so that **counts by dimension, fund, and actionable findings are easy to review and share**.
- **Acceptance Criteria:**
  - Running `dq_check.py` prints dimension and fund breakdowns and writes `dq_summary.json`, `dq_issues.csv`, and `dq_report.md` (`195` pass, `3` fail, `2` warning, `6` `not_applicable`, `0` unmapped across 41 fields).
- **Status:** **Done**

### US-06: Load Input Data Directly from External CSV or JSON Files
- **Story:** As a **data engineer**, I want **the validation script to accept external `.csv` or `.json` files via `--input-file`**, so that **additional fund records can be validated without editing default records**.
- **Acceptance Criteria:**
  - `--input-file` and `--output-dir` CLI options parse `.json` and `.csv` inputs and write updated governance reports.
- **Status:** **Done**

### US-07: Add Automated Unit Tests and Raw KID PDF/Text Parsing
- **Story:** As a **data quality engineer**, I want **automated unit tests and raw KID document extraction**, so that **validation logic is regression-tested and source fields are parsed directly from KID documents**.
- **Acceptance Criteria:**
  - Unit tests cover boundary values, date/chronology checks, cost reconciliation, and CSV/JSON input loading.
  - Extraction pipeline parses KID sections/annexes directly rather than relying solely on manually normalized records.
- **Status:** **To Do**