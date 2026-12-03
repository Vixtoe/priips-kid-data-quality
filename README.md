# PRIIPs KID Field Mapping & Data Quality Check

![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-Data%20Validation-150458?logo=pandas&logoColor=white)
![Jira](https://img.shields.io/badge/Jira-Kanban%20Backlog-0052CC?logo=jira&logoColor=white)
![Confluence](https://img.shields.io/badge/Confluence-Documentation-172B4D?logo=confluence&logoColor=white)
![Regulation](https://img.shields.io/badge/EU%20PRIIPs-1286%2F2014%20%7C%202017%2F653-003399)
![Status](https://img.shields.io/badge/Status-Portfolio%20Prototype-2ea44f)

## Project overview

This project compares two public PRIIPs Key Information Documents (KIDs): an equity ETF (ISIN `IE00BF2B0K52`, Franklin EM Multi-Factor Equity UCITS ETF) and a credit bond fund (ISIN `IE00BF7MPY22`, Vanguard Global Credit Bond Fund). It covers a field inventory, a target schema mapping, a `pandas` data-quality script, and a product backlog.

## Business context

This project explores how pre-contractual retail fund disclosure data is structured and validated under PRIIPs rules: Article 8 of Regulation (EU) No 1286/2014 (the KID requirements) and Delegated Regulation (EU) 2017/653 (the detailed content and presentation rules, including the Annex I template). It is a portfolio prototype, not a production system.

## Repository structure

- `README.md`: project summary, run instructions, findings, limitations, and next steps
- `requirements.md`: KID purpose, target audience, core sections, and sample user stories
- `field_inventory.md`: section, field name, raw value, data type, and completeness notes for both KIDs
- `data_mapping.md`: target schema, transformations, and validation rules (41 fields)
- `dq_check.py`: `pandas` script for completeness, range and format, and cross-document checks
- `backlog.md`: user stories with acceptance criteria and status (`Done` or `To Do`)
- `confluence_requirements.png`: screenshot of the published Requirements page in Confluence
- `jira_board.png`: screenshot of the PRIIPs KID Validation Kanban board in Jira

## Approach

1. **Field inventory:** Extracted section, field name, raw value, data type, and completeness notes from both source KIDs. Fields the documents do not state are flagged, not filled in.
2. **Data mapping:** Defined a target schema of 41 fields, with source fields, transformations, and validation rules.
3. **Data-quality check:** `dq_check.py` validates 18 of the 41 fields for both funds. It detects missing fields, out-of-range or invalid values, and cross-document format differences. It prints a summary count table and a detailed issue list.
4. **Backlog:** Implemented checks are marked `Done`. Planned enhancements are marked `To Do`, each with acceptance criteria.

## Data mapping summary

The validation script covers:
- **Product identification:** `product_name`, `share_class_name`, `isin`
- **Dates and governance:** `kid_production_date`, `complexity_warning_text`, `nav_termination_threshold_amount`
- **Fund attributes:** `sfdr_classification`, `base_currency_code`
- **Risk and holding horizon:** `sri_score`, `recommended_holding_period_years`, `example_investment_amount`
- **Performance scenarios:** `scenario_annual_return_pct`, `scenario_historical_period`
- **Costs:** `total_costs_amount`, `reduction_in_yield_pct`, `ongoing_management_cost_pct`, `transaction_cost_pct`
- **Fixed-income metrics:** applicable to the bond fund only. Marked not applicable for the equity ETF.

The remaining mapping rows, such as manufacturer details, depositary, and complaints contacts, are documented in `data_mapping.md` but not yet checked by the script.

## Data flow

Each field moves through the same steps, from the source KID to a validation result:

```mermaid
flowchart LR
    A[Source KID<br/>raw text] --> B[Field inventory<br/>field_inventory.md]
    B --> C[Normalization<br/>entered by hand]
    C --> D[Target schema<br/>data_mapping.md]
    D --> E[Validation<br/>dq_check.py]
    E --> F[Issue report<br/>missing / range / format]
```

| KID section | Source field (raw) | Transformation | Target field | Validation check |
|---|---|---|---|---|
| Risk and holding period | "5 year(s)" | Text converted to integer | `recommended_holding_period_years` | Range check |
| Performance scenarios | Issuer-reported period text | None (kept as stated) | `scenario_historical_period` | Cross-document format check |
| Fund attributes | Currency not stated as a field | None (value missing) | `base_currency_code` | Completeness check |
| Governance | Complexity warning (equity ETF) | None (value missing) | `complexity_warning_text` | Completeness check |

**Where lineage is limited:** normalized values are entered by hand rather than parsed from the raw text, so the transformation step is not automated. Parsing raw KID strings is the first item under Next steps.

## How to run the script

Requires Python 3.9 or later.

1. Install pandas: `pip3 install pandas`
2. From the project folder, run: `python3 dq_check.py`

## Key findings

Running `dq_check.py` produced **6 total issues**: **5 missing fields**, **0 out-of-range values**, and **1 inconsistent format**.

- **Missing fields (5):**
  - Equity ETF (`IE00BF2B0K52`): `complexity_warning_text`, `nav_termination_threshold_amount`
  - Bond fund (`IE00BF7MPY22`): `sfdr_classification`, `base_currency_code`, `fixed_income_metrics`
- **Not applicable (not counted):** `fixed_income_metrics` for the equity ETF, since fixed-income metrics do not apply to equity funds.
- **Inconsistent format (1):** `scenario_historical_period` uses `Month YYYY - Month YYYY` for the equity ETF (`October 2017 - October 2022`) and `YYYY - YYYY` for the bond fund (`2020 - 2023`). This reflects how each issuer reports its scenario periods. The fix could be a normalization step in the pipeline, or a report to the issuer.

## Limitations

- The checks validate these two documents, not any KID in general. Field definitions are typed into `dq_check.py`.
- Normalized values were entered by hand from the raw KID text (for example, `"5 year(s)"` becomes `5`). The script validates the normalized values. It does not parse the raw strings.
- The bond fund's base currency is flagged as missing because the KID does not state it as a field, even though all of its amounts are in USD.
- Article 8 of Regulation (EU) No 1286/2014 does not require an SFDR category. The equity KID includes one, so the script checks it, but it is not a mandatory KID field under the regulation.
- Regulatory rules should be verified against PRIIPs legislation and each issuer's official KID and prospectus.

## Project tracking

Documentation and backlog items for this prototype are organized in Confluence (**PRIIPs KID Field Mapping**) and Jira (**PRIIPs KID Validation** Kanban board, with `US-01` to `US-05` in **Done** and `US-06` to `US-07` in **To Do**):

![Confluence Requirements Page](confluence_requirements.png)
![Jira Kanban Board](jira_board.png)

## Next steps

- Parse raw KID strings automatically, and load records from an external CSV or JSON file.
- Export validation reports to disk.
- Add unit tests for boundary values, date parsing, and cross-fund checks.
- Implement the remaining mapping rules.
