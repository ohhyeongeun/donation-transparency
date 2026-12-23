#!/usr/bin/env python3
"""Donation transparency scoring prototype.

Sample data only — fictional organizations.
Missing areas are excluded; coverage is reported. No total below 50% coverage.
"""
import json
import math
import sys

WEIGHTS = {
    "disclosure": 0.25,
    "program_ratio": 0.20,
    "audit": 0.15,
    "governance": 0.15,
    "traceability": 0.15,
    "outcomes": 0.10,
}
LABELS = {
    "disclosure": "재무 공시",
    "program_ratio": "사업비 비율",
    "audit": "감사",
    "governance": "거버넌스",
    "traceability": "사용처 추적",
    "outcomes": "성과 보고",
}


def ratio_to_score(pct: float) -> float:
    if pct >= 85:
        return 100.0
    if pct >= 80:
        return 75.0
    if pct >= 65:
        return 50.0
    if pct >= 40:
        return 25.0
    return 0.0


def _validated(value, key: str) -> float:
    """Reject booleans, non-numbers, NaN/inf, and out-of-range values.

    Area scores and the program ratio are percentages in [0, 100];
    silently clamping bad input would hide data errors.
    """
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{key}: expected a number or null, got {value!r}")
    v = float(value)
    if not math.isfinite(v) or not 0.0 <= v <= 100.0:
        raise ValueError(f"{key}: value {v} outside [0, 100]")
    return v


def score_org(org: dict) -> dict:
    if not isinstance(org, dict):
        raise ValueError(f"org: expected an object, got {org!r}")
    areas = org.get("areas", {})
    if not isinstance(areas, dict):
        raise ValueError("areas: expected an object")
    unknown = set(areas) - set(WEIGHTS)
    if unknown:
        raise ValueError(f"unknown area(s): {sorted(unknown)}")
    total, coverage, detail = 0.0, 0.0, {}
    for key, weight in WEIGHTS.items():
        value = areas.get(key)
        if value is None:
            detail[key] = None
            continue
        v = _validated(value, key)
        s = ratio_to_score(v) if key == "program_ratio" else v
        detail[key] = s
        total += s * weight
        coverage += weight
    overall = total / coverage if coverage >= 0.5 else None
    return {"detail": detail, "coverage": coverage, "overall": overall}


def grade(overall):
    if overall is None:
        return "판정 보류 (공개 정보 부족 — 부정행위의 증거가 아님)"
    if overall >= 85:
        return "매우 투명"
    if overall >= 70:
        return "투명"
    if overall >= 60:
        return "보통"
    return "공개 정보 부족"


def main(path: str) -> None:
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    print(data.get("notice", ""))
    for org in data["orgs"]:
        r = score_org(org)
        print(f"\n{org['name']} [{org['type']}] 기준연도: {org.get('reference_year') or '미확인'}")
        for key in WEIGHTS:
            v = r["detail"][key]
            print(f"  {LABELS[key]:<8} {'미확인' if v is None else f'{v:.0f}점'}")
        overall = r["overall"]
        print(f"  총점: {'—' if overall is None else f'{overall:.1f}'} "
              f"(커버리지 {r['coverage']*100:.0f}%) — {grade(overall)}")
        flow = org.get("donation_flow_sample")
        if flow:
            print(f"  기부금 100원 중: 사업 {flow['program']}원, "
                  f"관리 {flow['admin']}원, 모금 {flow['fundraising']}원 (샘플)")


if __name__ == "__main__":
    try:
        main(sys.argv[1] if len(sys.argv) > 1 else "data/sample_orgs.json")
    except (OSError, ValueError, KeyError, TypeError) as e:
        print(f"error: {e}", file=sys.stderr)
        sys.exit(1)
