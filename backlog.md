# Jira-Style Backlog

### US-01: Extract and Load Dual-Fund KID Field Records
* **Story:** As a **data engineer**, I want **to load extracted fields from both the equity and bond KIDs into a structured `pandas` DataFrame**, so that **both documents can be processed through a single validation pipeline**.
* **Acceptance Criteria:**
  * Both `IE00BF2B0K52` (equity) and `IE00BF7MPY22` (bond) records are loaded with `fund_id`, `fund_type`, `target_field`, `source_field`, `raw_value`, `normalized_value`, `data_type`, `format_pattern`, and `is_missing_in_doc`.
  * Each record retains both the raw KID string and the normalized value used for validation.
* **Status:** **Done**

### US-02: Detect Missing or Unfound KID Fields
* **Story:** As a **regulatory reporting intern**, I want **the validation script to flag missing or unfound fields across each KID**, so that **incomplete disclosures are surfaced before downstream use**.
* **Acceptance Criteria:**
  * Any record marked `is_missing_in_doc=True` or having a `None` / `NaN` / blank `normalized_value` is logged as a `missing_field` issue.
  * Missing items in `IE00BF2B0K52` (complexity warning, NAV termination threshold) and `IE00BF7MPY22` (SFDR category, base currency, fixed-income numerical metrics) are reported without inventing values.
  * Fixed-income metrics are marked `NOT_APPLICABLE` for `IE00BF2B0K52` and are not reported as missing, since they do not apply to equity funds.
* **Status:** **Done**

### US-03: Validate Field Ranges, Formats, and Allowed Values
* **Story:** As a **data quality engineer**, I want **every populated field to be checked against its data mapping validation rule**, so that **invalid dates, out-of-range scores or percentages, and malformed identifiers are caught automatically**.
* **Acceptance Criteria:**
  * Checks enforce ISIN structure, valid `DD/MM/YYYY` KID dates, `SRI` integers in `1..7`, positive holding periods and example investment amounts, non-negative monetary figures, allowed SFDR categories (`Article 6`, `Article 8`, `Article 9`), 3-letter currency codes, and percentage bounds.
  * Any rule failure is recorded with `issue_type="out_of_range"` and a descriptive detail message.
* **Status:** **Done**

### US-04: Flag Cross-Document Format Inconsistencies
* **Story:** As a **data product analyst**, I want **the script to compare field representations across the equity and bond KIDs**, so that **inconsistent formats, such as `Month YYYY - Month YYYY` versus `YYYY - YYYY` scenario periods, are highlighted**.
* **Acceptance Criteria:**
  * The script groups records by `target_field` across both funds and compares `format_pattern`.
  * When `format_pattern` differs between `IE00BF2B0K52` and `IE00BF7MPY22`, an `inconsistent_format` issue is emitted referencing both raw values and patterns.
* **Status:** **Done**

### US-05: Generate Console Summary and Issue List Report
* **Story:** As a **product manager**, I want **the script to output both issue counts by category and a detailed list of every issue**, so that **triage priorities are clear at a glance**.
* **Acceptance Criteria:**
  * Running the script prints a summary table with counts for `missing_field`, `out_of_range`, and `inconsistent_format`, plus the total issue count.
  * Running the script prints each individual issue with fund ID, fund type, target field, raw value, issue type, and detail.
* **Status:** **Done**

### US-06: Load Input Data Directly from External CSV or JSON Files
* **Story:** As a **data engineer**, I want **the `pandas` script to read KID records from an external CSV or JSON file instead of a hardcoded Python list**, so that **new KIDs can be validated without modifying code**.
* **Acceptance Criteria:**
  * A `read_csv` or `read_json` loader validates required column names before running checks.
  * Sample CSV data for `IE00BF2B0K52` and `IE00BF7MPY22` runs end-to-end with identical results.
* **Status:** **To Do**

### US-07: Export Validation Results to CSV/JSON and Add Unit Tests
* **Story:** As a **data quality engineer**, I want **automated unit tests and optional CSV/JSON report export**, so that **validation logic is regression-tested and shareable with stakeholders**.
* **Acceptance Criteria:**
  * Unit tests (`pytest` or `unittest`) cover missing fields, boundary values (e.g., SRI `1` and `7`, percentages `0` and `100`), invalid dates, and cross-fund format mismatches.
  * An optional output flag writes the summary and detailed issues to files.
* **Status:** **To Do**
