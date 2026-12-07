from __future__ import annotations

import argparse
import csv
import json
import re
from datetime import datetime
from pathlib import Path
from typing import Any

ALL_41_FIELDS: list[str] = [
    # 18 implemented / actively checked fields
    "product_name",
    "share_class_name",
    "isin",
    "kid_production_date",
    "complexity_warning_text",
    "nav_termination_threshold_amount",
    "sfdr_classification",
    "base_currency_code",
    "sri_score",
    "recommended_holding_period_years",
    "example_investment_amount",
    "scenario_annual_return_pct",
    "scenario_historical_period",
    "total_costs_amount",
    "reduction_in_yield_pct",
    "ongoing_management_cost_pct",
    "transaction_cost_pct",
    "fixed_income_metrics",
    # 23 unmapped / pending schema fields
    "umbrella_fund_name",
    "umbrella_registration_number",
    "legal_structure_type",
    "maturity_status",
    "management_company_name",
    "manufacturer_website_url",
    "manufacturer_phone",
    "competent_authority_name",
    "authorisation_jurisdiction",
    "investment_objective_text",
    "investment_policy_summary",
    "management_approach",
    "benchmark_name",
    "income_distribution_policy",
    "dealing_frequency_summary",
    "target_retail_investor_profile",
    "product_availability_summary",
    "depositary_name",
    "capital_protection_status",
    "additional_material_risks",
    "compensation_scheme_status",
    "minimum_holding_period_years",
    "complaints_contact_info",
]

IMPLEMENTED_18_FIELDS: list[str] = ALL_41_FIELDS[:18]
UNMAPPED_23_FIELDS: list[str] = ALL_41_FIELDS[18:]

DEFAULT_RECORDS: list[dict[str, Any]] = [
    {
        "fund_id": "IE00BF2B0K52",
        "asset_class": "equity_etf",
        "product_name": "Franklin EM Multi-Factor Equity UCITS ETF",
        "share_class_name": "Class SINGLCLASS",
        "isin": "IE00BF2B0K52",
        "kid_production_date": "06/10/2025",
        "complexity_warning_text": None,
        "nav_termination_threshold_amount": None,
        "sfdr_classification": "Article 6",
        "base_currency_code": "USD",
        "sri_score": 4,
        "recommended_holding_period_years": 5,
        "example_investment_amount": 10000.0,
        "scenario_annual_return_pct": -45.70,
        "scenario_historical_period": "October 2017 - October 2022",
        "total_costs_amount": 53.0,
        "reduction_in_yield_pct": 0.5,
        "ongoing_management_cost_pct": 0.30,
        "transaction_cost_pct": 0.23,
        "fixed_income_metrics": None,
    },
    {
        "fund_id": "IE00BF7MPY22",
        "asset_class": "fixed_income_bond",
        "product_name": "Vanguard Global Credit Bond Fund",
        "share_class_name": "Institutional Plus USD Hedged Accumulation Shares",
        "isin": "IE00BF7MPY22",
        "kid_production_date": "29/09/2026",
        "complexity_warning_text": (
            "You are about to purchase a Fund that is not simple and may be difficult to understand."
        ),
        "nav_termination_threshold_amount": 100_000_000.0,
        "sfdr_classification": None,
        "base_currency_code": None,
        "sri_score": 3,
        "recommended_holding_period_years": 3,
        "example_investment_amount": 10000.0,
        "scenario_annual_return_pct": -19.70,
        "scenario_historical_period": "2020 - 2023",
        "total_costs_amount": 41.0,
        "reduction_in_yield_pct": 0.4,
        "ongoing_management_cost_pct": 0.20,
        "transaction_cost_pct": 0.21,
        "fixed_income_metrics": None,
    },
]


def is_missing(value: Any) -> bool:
    if value is None:
        return True
    if isinstance(value, str) and value.strip() == "":
        return True
    return False


def valid_ddmmyyyy(date_str: Any) -> bool:
    if not isinstance(date_str, str):
        return False
    try:
        datetime.strptime(date_str.strip(), "%d/%m/%Y")
        return True
    except ValueError:
        return False


def scenario_pattern(period_str: Any) -> str:
    if not isinstance(period_str, str) or not period_str.strip():
        return "MISSING"
    s = period_str.strip()
    if re.fullmatch(r"[A-Za-z]+\s+\d{4}\s*-\s*[A-Za-z]+\s+\d{4}", s):
        return "MONTH_YEAR_RANGE"
    if re.fullmatch(r"\d{4}\s*-\s*\d{4}", s):
        return "YEAR_RANGE"
    return "OTHER"


def run_governance_checks(records: list[dict[str, Any]]) -> dict[str, Any]:
    findings: list[dict[str, Any]] = []
    pass_count = 0
    fail_count = 0
    warning_count = 0
    unmapped_count = 0

    dim_counts: dict[str, dict[str, int]] = {
        "completeness": {"pass": 0, "fail": 0, "warning": 0, "unmapped": 0},
        "validity_format": {"pass": 0, "fail": 0, "warning": 0, "unmapped": 0},
        "mapping_coverage": {"pass": 0, "fail": 0, "warning": 0, "unmapped": 0},
    }
    fund_counts: dict[str, dict[str, int]] = {}

    def record_outcome(
        fund_id: str,
        field: str,
        dimension: str,
        status: str,
        issue_type: str,
        detail: str,
    ) -> None:
        nonlocal pass_count, fail_count, warning_count, unmapped_count
        fund_counts.setdefault(fund_id, {"pass": 0, "fail": 0, "warning": 0, "unmapped": 0})

        if status == "pass":
            pass_count += 1
        elif status == "fail":
            fail_count += 1
        elif status == "warning":
            warning_count += 1
        elif status == "unmapped":
            unmapped_count += 1

        dim_counts[dimension][status] += 1
        fund_counts[fund_id][status] += 1

        if status != "pass":
            findings.append(
                {
                    "fund_id": fund_id,
                    "field": field,
                    "dimension": dimension,
                    "status": status,
                    "issue_type": issue_type,
                    "detail": detail,
                }
            )

    for rec in records:
        fund_id = str(rec.get("fund_id", "UNKNOWN"))

        for field in IMPLEMENTED_18_FIELDS:
            val = rec.get(field)
            if is_missing(val):
                record_outcome(
                    fund_id=fund_id,
                    field=field,
                    dimension="completeness",
                    status="fail",
                    issue_type="missing_field",
                    detail=f"Field '{field}' is missing or null for {fund_id}.",
                )
            else:
                record_outcome(
                    fund_id=fund_id,
                    field=field,
                    dimension="completeness",
                    status="pass",
                    issue_type="none",
                    detail=f"Field '{field}' is populated.",
                )

                if field == "isin":
                    ok = isinstance(val, str) and bool(re.fullmatch(r"[A-Z]{2}[A-Z0-9]{9}[0-9]", val.strip()))
                    record_outcome(
                        fund_id, field, "validity_format",
                        "pass" if ok else "fail",
                        "none" if ok else "invalid_format",
                        f"ISIN '{val}' {'matches' if ok else 'fails'} ISO 6166 pattern.",
                    )
                elif field == "kid_production_date":
                    ok = valid_ddmmyyyy(val)
                    record_outcome(
                        fund_id, field, "validity_format",
                        "pass" if ok else "fail",
                        "none" if ok else "invalid_date",
                        f"Date '{val}' {'is a valid' if ok else 'is not a valid'} DD/MM/YYYY date.",
                    )
                elif field == "sfdr_classification":
                    ok = val in {"Article 6", "Article 8", "Article 9"}
                    record_outcome(
                        fund_id, field, "validity_format",
                        "pass" if ok else "fail",
                        "none" if ok else "invalid_category",
                        f"SFDR value '{val}' {'is allowed' if ok else 'is outside allowed SFDR set'}.",
                    )
                elif field == "base_currency_code":
                    ok = isinstance(val, str) and bool(re.fullmatch(r"[A-Z]{3}", val.strip()))
                    record_outcome(
                        fund_id, field, "validity_format",
                        "pass" if ok else "fail",
                        "none" if ok else "invalid_currency_code",
                        f"Currency '{val}' {'is a 3-letter code' if ok else 'fails 3-letter ISO code check'}.",
                    )
                elif field == "sri_score":
                    ok = isinstance(val, int) and not isinstance(val, bool) and 1 <= val <= 7
                    record_outcome(
                        fund_id, field, "validity_format",
                        "pass" if ok else "fail",
                        "none" if ok else "out_of_range",
                        f"SRI score {val} {'is within 1..7' if ok else 'is outside 1..7'}.",
                    )
                elif field == "recommended_holding_period_years":
                    ok = isinstance(val, int) and not isinstance(val, bool) and val > 0
                    record_outcome(
                        fund_id, field, "validity_format",
                        "pass" if ok else "fail",
                        "none" if ok else "out_of_range",
                        f"RHP {val} {'is positive' if ok else 'must be > 0'}.",
                    )
                elif field in {"example_investment_amount", "total_costs_amount", "nav_termination_threshold_amount"}:
                    ok = isinstance(val, (int, float)) and not isinstance(val, bool) and float(val) >= 0.0
                    record_outcome(
                        fund_id, field, "validity_format",
                        "pass" if ok else "fail",
                        "none" if ok else "out_of_range",
                        f"Numeric amount {val} {'is >= 0' if ok else 'is negative or non-numeric'}.",
                    )
                elif field == "scenario_annual_return_pct":
                    ok = isinstance(val, (int, float)) and not isinstance(val, bool) and -100.0 <= float(val) <= 500.0
                    record_outcome(
                        fund_id, field, "validity_format",
                        "pass" if ok else "fail",
                        "none" if ok else "out_of_range",
                        f"Return pct {val} {'is within [-100, 500]' if ok else 'is out of range'}.",
                    )
                elif field in {"reduction_in_yield_pct", "ongoing_management_cost_pct", "transaction_cost_pct"}:
                    ok = isinstance(val, (int, float)) and not isinstance(val, bool) and 0.0 <= float(val) <= 100.0
                    record_outcome(
                        fund_id, field, "validity_format",
                        "pass" if ok else "fail",
                        "none" if ok else "out_of_range",
                        f"Cost pct {val} {'is within [0, 100]' if ok else 'is out of range'}.",
                    )
                elif field == "scenario_historical_period":
                    pat = scenario_pattern(val)
                    ok = pat in {"MONTH_YEAR_RANGE", "YEAR_RANGE"}
                    record_outcome(
                        fund_id, field, "validity_format",
                        "pass" if ok else "fail",
                        "none" if ok else "invalid_format",
                        f"Scenario period '{val}' matched pattern {pat}.",
                    )

        for field in IMPLEMENTED_18_FIELDS:
            record_outcome(
                fund_id, field, "mapping_coverage", "pass", "none",
                f"Field '{field}' is implemented in target schema check pipeline.",
            )
        for field in UNMAPPED_23_FIELDS:
            record_outcome(
                fund_id, field, "mapping_coverage", "unmapped", "unmapped_field",
                f"Field '{field}' is in target schema dictionary but not yet mapped/checked.",
            )

    patterns_by_fund = {
        str(r.get("fund_id", "UNKNOWN")): scenario_pattern(r.get("scenario_historical_period"))
        for r in records
    }
    if len(set(patterns_by_fund.values())) > 1:
        for fid, pat in patterns_by_fund.items():
            record_outcome(
                fund_id=fid,
                field="scenario_historical_period",
                dimension="validity_format",
                status="warning",
                issue_type="inconsistent_format",
                detail=(
                    f"Cross-KID format mismatch on scenario_historical_period: "
                    f"patterns observed across funds = {patterns_by_fund} (this fund = {pat})."
                ),
            )

    total_issues = fail_count + warning_count
    return {
        "schema_total_fields": len(ALL_41_FIELDS),
        "implemented_fields": len(IMPLEMENTED_18_FIELDS),
        "unmapped_fields": len(UNMAPPED_23_FIELDS),
        "funds_evaluated": [str(r.get("fund_id", "UNKNOWN")) for r in records],
        "counts": {
            "pass": pass_count,
            "fail": fail_count,
            "warning": warning_count,
            "unmapped": unmapped_count,
            "total_issues": total_issues,
        },
        "by_dimension": dim_counts,
        "by_fund": fund_counts,
        "findings": findings,
    }


def write_outputs(result: dict[str, Any], output_dir: Path) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)

    (output_dir / "dq_summary.json").write_text(json.dumps(result, indent=2), encoding="utf-8")

    with (output_dir / "dq_issues.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f, fieldnames=["fund_id", "field", "dimension", "status", "issue_type", "detail"]
        )
        writer.writeheader()
        writer.writerows(result["findings"])

    c = result["counts"]
    lines = [
        "# PRIIPs KID Data Quality Governance Report",
        "",
        f"- **Funds evaluated:** {', '.join(result['funds_evaluated'])}",
        f"- **Schema coverage:** {result['implemented_fields']} implemented / {result['unmapped_fields']} unmapped ({result['schema_total_fields']} total fields)",
        f"- **Totals:** {c['pass']} pass | {c['fail']} fail | {c['warning']} warning | {c['unmapped']} unmapped | {c['total_issues']} total issues (fail + warning)",
        "",
        "## Counts by Governance Dimension",
        "",
        "| Dimension | Pass | Fail | Warning | Unmapped |",
        "| :--- | :---: | :---: | :---: | :---: |",
    ]
    for dim, d in result["by_dimension"].items():
        lines.append(f"| `{dim}` | {d['pass']} | {d['fail']} | {d['warning']} | {d['unmapped']} |")

    lines.extend([
        "",
        "## Counts by Fund",
        "",
        "| Fund | Pass | Fail | Warning | Unmapped |",
        "| :--- | :---: | :---: | :---: | :---: |",
    ])
    for fid, fc in result["by_fund"].items():
        lines.append(f"| `{fid}` | {fc['pass']} | {fc['fail']} | {fc['warning']} | {fc['unmapped']} |")

    lines.extend([
        "",
        "## Flagged Items (Fail, Warning, Unmapped)",
        "",
        "| Fund | Field | Dimension | Status | Issue Type | Detail |",
        "| :--- | :--- | :--- | :--- | :--- | :--- |",
    ])
    for item in result["findings"]:
        lines.append(
            f"| `{item['fund_id']}` | `{item['field']}` | `{item['dimension']}` | "
            f"`{item['status']}` | `{item['issue_type']}` | {item['detail']} |"
        )

    (output_dir / "dq_report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Run PRIIPs KID data quality governance checks.")
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path("reports"),
        help="Directory where dq_summary.json, dq_issues.csv, and dq_report.md are written.",
    )
    args = parser.parse_args()

    result = run_governance_checks(DEFAULT_RECORDS)
    write_outputs(result, args.output_dir)

    c = result["counts"]
    print(f"Funds evaluated: {', '.join(result['funds_evaluated'])}")
    print(
        f"Summary -> pass: {c['pass']}, fail: {c['fail']}, warning: {c['warning']}, "
        f"unmapped: {c['unmapped']}, total_issues: {c['total_issues']}"
    )
    for dim, d in result["by_dimension"].items():
        print(f"  [{dim}] pass={d['pass']} fail={d['fail']} warning={d['warning']} unmapped={d['unmapped']}")
    print(f"Wrote reports to: {args.output_dir.resolve()}")


if __name__ == "__main__":
    main()