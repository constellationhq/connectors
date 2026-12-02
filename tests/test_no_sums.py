"""No bridge adds up a quantity Constellation totals itself (GB, passes, minutes): the API's
totals count overlapping passes of one radio or antenna once, a sum here counts them twice."""

import re
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
# += onto a string literal builds text, not a total.
SUM = re.compile(r"\bsum\(|\.reduce\(|\+=(?!\s*[fr]?[\"'`])")
QUANTITY = re.compile(
    r"\b(gb|p10|p50|p90|passes|counted_passes|minutes|sellable_min|delivered_gb|possible_gb"
    r"|recovered_gb|streamed_gb)\b"
)


def sums(text: str) -> list[str]:
    return [line.strip() for line in text.splitlines() if SUM.search(line) and QUANTITY.search(line)]


@pytest.mark.parametrize(
    "line",
    [
        'values["expected_gb_next_24h_p50"] = round(sum(s["gb"] for s in satellites), 3)',
        '"GB_P50": round(sum(r["value"]["p50"] for r in rows), 3),',
        "day.reduce((s, b) => s + b.counted_passes, 0)",
        "buckets[k].p50 += g.p50;",
    ],
)
def test_the_guard_catches_a_sum_of_what_the_api_totals(line):
    assert sums(line)


def test_no_bridge_sums_what_the_api_totals():
    files = subprocess.run(
        ["git", "ls-files", "bridges", "clients/python/src", "clients/typescript/src", "cli"],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=True,
    ).stdout.split()
    found = {
        f: hits
        for f in files
        if f.endswith((".py", ".js", ".ts", ".go")) and not f.endswith("_test.go")
        if (hits := sums((ROOT / f).read_text()))
    }
    assert found == {}, "read the run's totals (results.run_totals) instead of adding these up"
