import re
from datetime import datetime
import pandas as pd


def build_kid_records() -> list[dict]:
    """Build KID field records strictly from the two provided KID documents."""
    records = [
        # --- Equity KID: Franklin EM Multi-Factor Equity UCITS ETF (IE00BF2B0K52) ---
        {
            "fund_id": "IE00BF2B0K52",
            "fund_type": "equity",
            "target_field": "product_name",
            "source_field": "Product name",
            "raw_value": "Franklin EM Multi-Factor Equity UCITS ETF",
            "normalized_value": "Franklin EM Multi-Factor Equity UCITS ETF",
            "data_type": "text",
            "format_pattern": "string",
            "is_missing_in_doc": False,
        },
        {
            "fund_id": "IE00BF2B0K52",
            "fund_type": "equity",
            "target_field": "share_class_name",
            "source_field": "Share class",
            "raw_value": "Class SINGLCLASS",
            "normalized_value": "Class SINGLCLASS",
            "data_type": "text",
            "format_pattern": "string",
            "is_missing_in_doc": False,
        },
        {
            "fund_id": "IE00BF2B0K52",
            "fund_type": "equity",
            "target_field": "isin",
            "source_field": "ISIN",
            "raw_value": "IE00BF2B0K52",
            "normalized_value": "IE00BF2B0K52",
            "data_type": "text",
            "format_pattern": "isin_12",
            "is_missing_in_doc": False,
        },
        {
            "fund_id": "IE00BF2B0K52",
            "fund_type": "equity",
            "target_field": "kid_production_date",
            "source_field": "Date of Production of the KID",
            "raw_value": "06/10/2025",
            "normalized_value": "06/10/2025",
            "data_type": "date",
            "format_pattern": "DD/MM/YYYY",
            "is_missing_in_doc": False,
        },
        {
            "fund_id": "IE00BF2B0K52",
            "fund_type": "equity",
            "target_field": "complexity_warning_text",
            "source_field": "Complexity warning",
            "raw_value": None,
            "normalized_value": None,
            "data_type": "text",
            "format_pattern": "string",
            "is_missing_in_doc": True,
        },
        {
            "fund_id": "IE00BF2B0K52",
            "fund_type": "equity",
            "target_field": "nav_termination_threshold_amount",
            "source_field": "NAV termination threshold",
            "raw_value": None,
            "normalized_value": None,
            "data_type": "number",
            "format_pattern": "numeric",
            "is_missing_in_doc": True,
        },
        {
            "fund_id": "IE00BF2B0K52",
            "fund_type": "equity",
            "target_field": "sfdr_classification",
            "source_field": "SFDR category",
            "raw_value": "Article 6",
            "normalized_value": "Article 6",
            "data_type": "category",
            "format_pattern": "sfdr_category",
            "is_missing_in_doc": False,
        },
        {
            "fund_id": "IE00BF2B0K52",
            "fund_type": "equity",
            "target_field": "base_currency_code",
            "source_field": "Base currency",
            "raw_value": "US dollar (USD)",
            "normalized_value": "USD",
            "data_type": "category",
            "format_pattern": "iso_currency_3",
            "is_missing_in_doc": False,
        },
        {
            "fund_id": "IE00BF2B0K52",
            "fund_type": "equity",
            "target_field": "sri_score",
            "source_field": "Summary Risk Indicator (SRI)",
            "raw_value": "4 out of 7",
            "normalized_value": 4,
            "data_type": "number",
            "format_pattern": "int_1_to_7",
            "is_missing_in_doc": False,
        },
        {
            "fund_id": "IE00BF2B0K52",
            "fund_type": "equity",
            "target_field": "recommended_holding_period_years",
            "source_field": "Recommended holding period",
            "raw_value": "5 year(s)",
            "normalized_value": 5,
            "data_type": "number",
            "format_pattern": "positive_int",
            "is_missing_in_doc": False,
        },
        {
            "fund_id": "IE00BF2B0K52",
            "fund_type": "equity",
            "target_field": "example_investment_amount",
            "source_field": "Example Investment",
            "raw_value": "10 000 USD",
            "normalized_value": 10000.0,
            "data_type": "number",
            "format_pattern": "positive_number",
            "is_missing_in_doc": False,
        },
        {
            "fund_id": "IE00BF2B0K52",
            "fund_type": "equity",
            "target_field": "scenario_annual_return_pct",
            "source_field": "Stress scenario - 1 year average return",
            "raw_value": "-45.70%",
            "normalized_value": -45.70,
            "data_type": "percentage",
            "format_pattern": "pct_bounds_-100_to_500",
            "is_missing_in_doc": False,
        },
        {
            "fund_id": "IE00BF2B0K52",
            "fund_type": "equity",
            "target_field": "scenario_historical_period",
            "source_field": "Unfavourable scenario period",
            "raw_value": "October 2017 - October 2022",
            "normalized_value": "October 2017 - October 2022",
            "data_type": "date",
            "format_pattern": "Month YYYY - Month YYYY",
            "is_missing_in_doc": False,
        },
        {
            "fund_id": "IE00BF2B0K52",
            "fund_type": "equity",
            "target_field": "total_costs_amount",
            "source_field": "Total costs - exit after 1 year",
            "raw_value": "53 USD",
            "normalized_value": 53.0,
            "data_type": "number",
            "format_pattern": "non_neg_number",
            "is_missing_in_doc": False,
        },
        {
            "fund_id": "IE00BF2B0K52",
            "fund_type": "equity",
            "target_field": "reduction_in_yield_pct",
            "source_field": "Annual cost impact - exit after 1 year",
            "raw_value": "0.5%",
            "normalized_value": 0.5,
            "data_type": "percentage",
            "format_pattern": "pct_0_to_100",
            "is_missing_in_doc": False,
        },
        {
            "fund_id": "IE00BF2B0K52",
            "fund_type": "equity",
            "target_field": "ongoing_management_cost_pct",
            "source_field": "Management fees and other administrative or operating costs",
            "raw_value": "0.30%",
            "normalized_value": 0.30,
            "data_type": "percentage",
            "format_pattern": "pct_0_to_100",
            "is_missing_in_doc": False,
        },
        {
            "fund_id": "IE00BF2B0K52",
            "fund_type": "equity",
            "target_field": "transaction_cost_pct",
            "source_field": "Transaction costs",
            "raw_value": "0.23%",
            "normalized_value": 0.23,
            "data_type": "percentage",
            "format_pattern": "pct_0_to_100",
            "is_missing_in_doc": False,
        },
        {
            # Not applicable to equity funds: marked NOT_APPLICABLE, not missing.
            "fund_id": "IE00BF2B0K52",
            "fund_type": "equity",
            "target_field": "fixed_income_metrics",
            "source_field": "Fixed-income numerical metrics (duration, YTM, credit score)",
            "raw_value": None,
            "normalized_value": "NOT_APPLICABLE",
            "data_type": "number",
            "format_pattern": "numeric",
            "is_missing_in_doc": False,
        },
        # --- Bond KID: Vanguard Global Credit Bond Fund (IE00BF7MPY22) ---
        {
            "fund_id": "IE00BF7MPY22",
            "fund_type": "bond",
            "target_field": "product_name",
            "source_field": "Product / Fund name",
            "raw_value": "Vanguard Global Credit Bond Fund",
            "normalized_value": "Vanguard Global Credit Bond Fund",
            "data_type": "text",
            "format_pattern": "string",
            "is_missing_in_doc": False,
        },
        {
            "fund_id": "IE00BF7MPY22",
            "fund_type": "bond",
            "target_field": "share_class_name",
            "source_field": "Share class",
            "raw_value": "Institutional Plus USD Hedged Accumulation Shares",
            "normalized_value": "Institutional Plus USD Hedged Accumulation Shares",
            "data_type": "text",
            "format_pattern": "string",
            "is_missing_in_doc": False,
        },
        {
            "fund_id": "IE00BF7MPY22",
            "fund_type": "bond",
            "target_field": "isin",
            "source_field": "ISIN",
            "raw_value": "IE00BF7MPY22",
            "normalized_value": "IE00BF7MPY22",
            "data_type": "text",
            "format_pattern": "isin_12",
            "is_missing_in_doc": False,
        },
        {
            "fund_id": "IE00BF7MPY22",
            "fund_type": "bond",
            "target_field": "kid_production_date",
            "source_field": "Date of KID",
            "raw_value": "29/09/2026",
            "normalized_value": "29/09/2026",
            "data_type": "date",
            "format_pattern": "DD/MM/YYYY",
            "is_missing_in_doc": False,
        },
        {
            "fund_id": "IE00BF7MPY22",
            "fund_type": "bond",
            "target_field": "complexity_warning_text",
            "source_field": "Complexity warning",
            "raw_value": "You are about to purchase a Fund that is not simple and may be difficult to understand.",
            "normalized_value": "You are about to purchase a Fund that is not simple and may be difficult to understand.",
            "data_type": "text",
            "format_pattern": "string",
            "is_missing_in_doc": False,
        },
        {
            "fund_id": "IE00BF7MPY22",
            "fund_type": "bond",
            "target_field": "nav_termination_threshold_amount",
            "source_field": "NAV termination threshold",
            "raw_value": "US$100 million",
            "normalized_value": 100_000_000.0,
            "data_type": "number",
            "format_pattern": "numeric",
            "is_missing_in_doc": False,
        },
        {
            "fund_id": "IE00BF7MPY22",
            "fund_type": "bond",
            "target_field": "sfdr_classification",
            "source_field": "SFDR category",
            "raw_value": None,
            "normalized_value": None,
            "data_type": "category",
            "format_pattern": "sfdr_category",
            "is_missing_in_doc": True,
        },
        {
            "fund_id": "IE00BF7MPY22",
            "fund_type": "bond",
            "target_field": "base_currency_code",
            "source_field": "Base currency",
            "raw_value": None,
            "normalized_value": None,
            "data_type": "category",
            "format_pattern": "iso_currency_3",
            "is_missing_in_doc": True,
        },
        {
            "fund_id": "IE00BF7MPY22",
            "fund_type": "bond",
            "target_field": "sri_score",
            "source_field": "Summary Risk Indicator (SRI)",
            "raw_value": "3 out of 7",
            "normalized_value": 3,
            "data_type": "number",
            "format_pattern": "int_1_to_7",
            "is_missing_in_doc": False,
        },
        {
            "fund_id": "IE00BF7MPY22",
            "fund_type": "bond",
            "target_field": "recommended_holding_period_years",
            "source_field": "Recommended holding period",
            "raw_value": "3 years",
            "normalized_value": 3,
            "data_type": "number",
            "format_pattern": "positive_int",
            "is_missing_in_doc": False,
        },
        {
            "fund_id": "IE00BF7MPY22",
            "fund_type": "bond",
            "target_field": "example_investment_amount",
            "source_field": "Example Investment",
            "raw_value": "USD 10,000",
            "normalized_value": 10000.0,
            "data_type": "number",
            "format_pattern": "positive_number",
            "is_missing_in_doc": False,
        },
        {
            "fund_id": "IE00BF7MPY22",
            "fund_type": "bond",
            "target_field": "scenario_annual_return_pct",
            "source_field": "Stress scenario - 1 year average return",
            "raw_value": "-19.70%",
            "normalized_value": -19.70,
            "data_type": "percentage",
            "format_pattern": "pct_bounds_-100_to_500",
            "is_missing_in_doc": False,
        },
        {
            "fund_id": "IE00BF7MPY22",
            "fund_type": "bond",
            "target_field": "scenario_historical_period",
            "source_field": "Unfavourable scenario period",
            "raw_value": "2020 - 2023",
            "normalized_value": "2020 - 2023",
            "data_type": "date",
            "format_pattern": "YYYY - YYYY",
            "is_missing_in_doc": False,
        },
        {
            "fund_id": "IE00BF7MPY22",
            "fund_type": "bond",
            "target_field": "total_costs_amount",
            "source_field": "Total costs - exit after 1 year",
            "raw_value": "USD 41",
            "normalized_value": 41.0,
            "data_type": "number",
            "format_pattern": "non_neg_number",
            "is_missing_in_doc": False,
        },
        {
            "fund_id": "IE00BF7MPY22",
            "fund_type": "bond",
            "target_field": "reduction_in_yield_pct",
            "source_field": "Annual cost impact - exit after 1 year",
            "raw_value": "0.4%",
            "normalized_value": 0.4,
            "data_type": "percentage",
            "format_pattern": "pct_0_to_100",
            "is_missing_in_doc": False,
        },
        {
            "fund_id": "IE00BF7MPY22",
            "fund_type": "bond",
            "target_field": "ongoing_management_cost_pct",
            "source_field": "Management fees and other administrative or operating costs",
            "raw_value": "0.20%",
            "normalized_value": 0.20,
            "data_type": "percentage",
            "format_pattern": "pct_0_to_100",
            "is_missing_in_doc": False,
        },
        {
            "fund_id": "IE00BF7MPY22",
            "fund_type": "bond",
            "target_field": "transaction_cost_pct",
            "source_field": "Transaction costs",
            "raw_value": "0.21%",
            "normalized_value": 0.21,
            "data_type": "percentage",
            "format_pattern": "pct_0_to_100",
            "is_missing_in_doc": False,
        },
        {
            "fund_id": "IE00BF7MPY22",
            "fund_type": "bond",
            "target_field": "fixed_income_metrics",
            "source_field": "Fixed-income numerical metrics (duration, YTM, credit score)",
            "raw_value": None,
            "normalized_value": None,
            "data_type": "number",
            "format_pattern": "numeric",
            "is_missing_in_doc": True,
        },
    ]
    return records


def is_valid_dd_mm_yyyy(val: object) -> bool:
    if not isinstance(val, str):
        return False
    if not re.fullmatch(r"\d{2}/\d{2}/\d{4}", val.strip()):
        return False
    try:
        datetime.strptime(val.strip(), "%d/%m/%Y")
        return True
    except ValueError:
        return False


def validate_row(row: pd.Series) -> list[tuple[str, str]]:
    """Return list of (issue_type, detail) for a single KID field row."""
    issues: list[tuple[str, str]] = []
    target = row["target_field"]
    val = row["normalized_value"]
    raw = row["raw_value"]

    # 0. Not-applicable fields are neither valid nor missing; skip them.
    if val == "NOT_APPLICABLE":
        return issues

    # 1. Missing field check
    if (
        bool(row["is_missing_in_doc"])
        or val is None
        or (isinstance(val, float) and pd.isna(val))
        or str(val).strip() == ""
    ):
        issues.append(("missing_field", f"Field '{target}' is missing or not found in KID."))
        return issues

    # 2. Rule-specific validation & out-of-range checks
    if target in ("product_name", "share_class_name", "complexity_warning_text"):
        if not isinstance(val, str) or len(val.strip()) == 0:
            issues.append(("out_of_range", f"'{target}' must be a non-empty string."))

    elif target == "isin":
        if not isinstance(val, str) or not re.fullmatch(r"[A-Z]{2}[A-Z0-9]{9}[0-9]", val.strip()):
            issues.append(("out_of_range", f"ISIN '{val}' fails 12-character ISO 6166 structure check."))

    elif target == "kid_production_date":
        if not is_valid_dd_mm_yyyy(val):
            issues.append(("out_of_range", f"Date '{val}' is not a valid DD/MM/YYYY calendar date."))

    elif target == "sfdr_classification":
        allowed_sfdr = {"Article 6", "Article 8", "Article 9"}
        if val not in allowed_sfdr:
            issues.append(("out_of_range", f"SFDR value '{val}' not in allowed set {sorted(allowed_sfdr)}."))

    elif target == "base_currency_code":
        if not isinstance(val, str) or not re.fullmatch(r"[A-Z]{3}", val.strip()):
            issues.append(("out_of_range", f"Currency code '{val}' must be a 3-letter uppercase ISO code."))

    elif target == "sri_score":
        if not isinstance(val, int) or isinstance(val, bool) or not (1 <= val <= 7):
            issues.append(("out_of_range", f"SRI score '{val}' must be an integer between 1 and 7 inclusive."))

    elif target in ("recommended_holding_period_years",):
        if not isinstance(val, int) or isinstance(val, bool) or val <= 0:
            issues.append(("out_of_range", f"Holding period '{val}' must be a positive integer (> 0)."))

    elif target in ("example_investment_amount",):
        if not isinstance(val, (int, float)) or val <= 0:
            issues.append(("out_of_range", f"Amount '{val}' must be positive (> 0)."))

    elif target in ("nav_termination_threshold_amount", "total_costs_amount"):
        if not isinstance(val, (int, float)) or val < 0:
            issues.append(("out_of_range", f"Amount '{val}' must be non-negative (>= 0)."))

    elif target == "scenario_annual_return_pct":
        if not isinstance(val, (int, float)) or not (-100.0 <= float(val) <= 500.0):
            issues.append(("out_of_range", f"Return percentage '{val}%' outside expected bounds [-100, 500]."))

    elif target in ("reduction_in_yield_pct", "ongoing_management_cost_pct", "transaction_cost_pct"):
        if not isinstance(val, (int, float)) or not (0.0 <= float(val) <= 100.0):
            issues.append(("out_of_range", f"Percentage '{val}%' must be between 0 and 100."))

    elif target == "scenario_historical_period":
        if not isinstance(val, str) or len(val.strip()) == 0:
            issues.append(("out_of_range", f"Scenario period '{raw}' must be a non-empty period string."))

    return issues


def check_cross_document_inconsistencies(df: pd.DataFrame) -> list[dict]:
    """Flag inconsistent formats or representations across the two KIDs."""
    cross_issues: list[dict] = []

    for target_field, group in df.groupby("target_field"):
        patterns = group["format_pattern"].dropna().unique().tolist()
        if len(patterns) > 1:
            details_by_fund = "; ".join(
                f"{r['fund_id']} (raw='{r['raw_value']}', pattern='{r['format_pattern']}')"
                for _, r in group.iterrows()
            )
            cross_issues.append(
                {
                    "fund_id": "BOTH",
                    "fund_type": "equity_vs_bond",
                    "target_field": target_field,
                    "raw_value": " | ".join(str(x) for x in group["raw_value"].tolist()),
                    "issue_type": "inconsistent_format",
                    "detail": f"Different raw/period format between KIDs: {details_by_fund}",
                }
            )

    return cross_issues


def run_quality_checks(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    issue_rows: list[dict] = []

    for _, row in df.iterrows():
        for issue_type, detail in validate_row(row):
            issue_rows.append(
                {
                    "fund_id": row["fund_id"],
                    "fund_type": row["fund_type"],
                    "target_field": row["target_field"],
                    "raw_value": row["raw_value"],
                    "issue_type": issue_type,
                    "detail": detail,
                }
            )

    issue_rows.extend(check_cross_document_inconsistencies(df))

    issues_df = pd.DataFrame(
        issue_rows,
        columns=["fund_id", "fund_type", "target_field", "raw_value", "issue_type", "detail"],
    )

    all_types = ["missing_field", "out_of_range", "inconsistent_format"]
    counts = issues_df["issue_type"].value_counts().to_dict() if not issues_df.empty else {}
    summary_df = pd.DataFrame(
        [{"issue_type": t, "issue_count": int(counts.get(t, 0))} for t in all_types]
    )
    return summary_df, issues_df


def main() -> None:
    df = pd.DataFrame(build_kid_records())
    summary_df, issues_df = run_quality_checks(df)

    print("=== SUMMARY REPORT: ISSUE COUNTS BY TYPE ===")
    print(summary_df.to_string(index=False))
    print(f"\nTotal issues found: {len(issues_df)}\n")

    print("=== DETAILED LIST OF ISSUES ===")
    for idx, issue in issues_df.iterrows():
        print(
            f"{idx + 1}. [{issue['issue_type']}] Fund={issue['fund_id']} ({issue['fund_type']}) "
            f"| Field={issue['target_field']} | Raw={issue['raw_value']} -> {issue['detail']}"
        )


if __name__ == "__main__":
    main()
