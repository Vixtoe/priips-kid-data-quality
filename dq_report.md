# PRIIPs KID Data Quality Governance Report

- **Funds evaluated:** IE00BF2B0K52, IE00BF7MPY22
- **Schema coverage:** 41 implemented / 0 unmapped (41 total fields)
- **Totals:** 195 pass | 3 fail | 2 warning | 6 not_applicable | 0 unmapped | 5 total issues (fail + warning)

## Counts by Governance Dimension

| Dimension | Pass | Fail | Warning | Not Applicable | Unmapped |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `completeness` | 73 | 3 | 0 | 6 | 0 |
| `validity_format` | 40 | 0 | 2 | 0 | 0 |
| `mapping_coverage` | 82 | 0 | 0 | 0 | 0 |

## Counts by Fund

| Fund | Pass | Fail | Warning | Not Applicable | Unmapped |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `IE00BF2B0K52` | 100 | 0 | 1 | 3 | 0 |
| `IE00BF7MPY22` | 95 | 3 | 1 | 3 | 0 |

## Actionable Findings (Fail, Warning, Unmapped)

| Fund | Source Document | Field | Dimension | Status | Issue Type | Detail |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `IE00BF7MPY22` | `KID_IE00BF7MPY22_2026-09-29_EN` | `sfdr_classification` | `completeness` | `fail` | `missing_field` | Mandatory/expected field 'sfdr_classification' is missing or null for IE00BF7MPY22. |
| `IE00BF7MPY22` | `KID_IE00BF7MPY22_2026-09-29_EN` | `base_currency_code` | `completeness` | `fail` | `missing_field` | Mandatory/expected field 'base_currency_code' is missing or null for IE00BF7MPY22. |
| `IE00BF7MPY22` | `KID_IE00BF7MPY22_2026-09-29_EN` | `fixed_income_metrics` | `completeness` | `fail` | `missing_field` | Mandatory/expected field 'fixed_income_metrics' is missing or null for IE00BF7MPY22. |
| `IE00BF2B0K52` | `KID_IE00BF2B0K52_2025-10-06_EN` | `scenario_historical_period` | `validity_format` | `warning` | `inconsistent_format` | Cross-KID format mismatch on scenario_historical_period: patterns={'IE00BF2B0K52': 'MONTH_YEAR_RANGE', 'IE00BF7MPY22': 'YEAR_RANGE'} (this fund=MONTH_YEAR_RANGE). |
| `IE00BF7MPY22` | `KID_IE00BF7MPY22_2026-09-29_EN` | `scenario_historical_period` | `validity_format` | `warning` | `inconsistent_format` | Cross-KID format mismatch on scenario_historical_period: patterns={'IE00BF2B0K52': 'MONTH_YEAR_RANGE', 'IE00BF7MPY22': 'YEAR_RANGE'} (this fund=YEAR_RANGE). |
