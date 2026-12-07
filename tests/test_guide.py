"""Automated offline tests for the Renters Rights Guide.

Verifies docs exist, word counts, working local links, README usage section,
license copyright line, credits, no stubs/placeholders, and no workflows dir.
Run with:  python3 -m pytest tests/ -q   or   python3 tests/test_guide.py
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
SITE = ROOT / "site"
README = ROOT / "README.md"
LICENSE = ROOT / "LICENSE"

EXPECTED_DOCS = [
    "lease-reading.md",
    "repairs.md",
    "documenting-conditions.md",
    "deposits.md",
    "checklist.md",
]

EXPECTED_HTML = [
    "index.html",
    "lease-reading.html",
    "repairs.html",
    "documenting-conditions.html",
    "deposits.html",
    "checklist.html",
]


def _read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def test_docs_exist():
    for name in EXPECTED_DOCS:
        assert (DOCS / name).is_file(), f"missing doc: {name}"


def test_three_plus_docs_over_3000_words():
    total = 0
    count = 0
    for name in EXPECTED_DOCS:
        text = _read(DOCS / name)
        words = len(text.split())
        if words > 0:
            total += words
            count += 1
    assert count >= 3, f"expected 3+ docs, found {count}"
    assert total >= 3000, f"expected 3000+ words, found {total}"


def test_html_pages_exist():
    for name in ["index.html", "lease-reading.html", "repairs.html",
                 "documenting-conditions.html", "deposits.html", "checklist.html"]:
        assert (SITE / name).is_file(), f"missing html page: {name}"


def test_css_referenced():
    css = SITE / "css" / "style.css"
    assert css.is_file(), "missing css/style.css"
    css_text = _read(css)
    assert "@media print" in css_text, "print styles missing from css"


def test_internal_links_resolve():
    """Every relative internal link in HTML must point to an existing local file."""
    link_re = re.compile(r'href="([^"]+)"')
    for html in SITE.glob("*.html"):
        text = _read(html)
        base = html.parent
        for href in link_re.findall(text):
            if href.startswith(("http://", "https://", "mailto:", "#")):
                continue  # external or anchor links are allowed
            target = (base / href).resolve()
            assert target.is_file(), f"broken link in {html.name}: {href} -> {target}"


def test_readme_usage_section():
    text = _read(README)
    assert "# Usage" in text or "## Usage" in text, "README missing Usage section"
    assert "open site/index.html" in text, "Usage section missing copy-paste command"
    assert "pytest tests/" in text or "python3 tests/test_guide.py" in text, \
        "Usage section missing test command"


def test_license_copyright_line():
    text = _read(LICENSE)
    assert "Copyright (c) 2026 Asdale Dynamics, LLC" in text, \
        "LICENSE missing exact copyright line"


def test_readme_credits():
    text = _read(README)
    assert "Asdale Dynamics, LLC" in text, "README missing Asdale Dynamics, LLC credit"


def test_no_stubs_todos_placeholders():
    pattern = re.compile(r"\b(TODO|FIXME|XXX|placeholder|Lorem ipsum|STUB)\b", re.IGNORECASE)
    files = list(DOCS.glob("*.md")) + list(SITE.glob("*.html")) + [README, LICENSE]
    for path in files:
        text = _read(path)
        assert not pattern.search(text), f"stub/todo/placeholder found in {path.name}"


def test_no_github_workflows():
    assert not (ROOT / ".github" / "workflows").exists(), ".github/workflows must not exist"


def test_checklist_printable():
    text = _read(SITE / "checklist.html")
    assert "Move-In Inspection Checklist" in text
    assert "signature" in text.lower(), "checklist missing signature block"


if __name__ == "__main__":
    # Minimal manual runner so the suite works without pytest installed.
    tests = [
        test_docs_exist,
        test_three_plus_docs_over_3000_words,
        test_html_pages_exist,
        test_css_referenced,
        test_internal_links_resolve,
        test_readme_usage_section,
        test_license_copyright_line,
        test_readme_credits,
        test_no_stubs_todos_placeholders,
        test_no_github_workflows,
        test_checklist_printable,
    ]
    failed = 0
    for test in tests:
        try:
            test()
            print(f"PASS {test.__name__}")
        except Exception as exc:  # noqa: BLE001
            failed += 1
            print(f"FAIL {test.__name__}: {exc}")
    print(f"\n{len(tests) - failed}/{len(tests)} tests passed")
    sys.exit(1 if failed else 0)
