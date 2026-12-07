# STATUS — Renters Rights Guide

## What was built

A beginner manual for renters dealing with repairs, security deposits, and lease questions, produced by Asdale Dynamics, LLC. Education only, not legal advice. Written plain-English, step by step, never condescending — matching the LLC's style of explaining things "like a friend would."

Files:
- `idea.md` — STEP 0 idea record with VERDICT: BUILD (concrete problem: first-time renters losing deposits due to no documentation)
- `docs/lease-reading.md` — reading a lease before signing (red flags, questions to ask)
- `docs/repairs.md` — requesting repairs in writing (sample letter, documentation, escalation)
- `docs/documenting-conditions.md` — move-in/move-out walkthroughs, photos, logs, deposit protection
- `docs/deposits.md` — security deposit basics (allowed deductions, step-by-step recovery, small claims)
- `docs/checklist.md` — printable move-in inspection checklist with signature block
- `site/index.html` — guide home page
- `site/lease-reading.html`, `site/repairs.html`, `site/documenting-conditions.html`, `site/deposits.html`, `site/checklist.html` — static HTML versions of all guides
- `site/css/style.css` — shared styles, including `@media print` for clean checklist printing
- `README.md` — overview, Usage section with copy-paste commands, credits Asdale Dynamics, LLC
- `LICENSE` — MIT License, copyright line exactly `Copyright (c) 2026 Asdale Dynamics, LLC`
- `tests/test_guide.py` — offline automated test suite (runs with pytest or plain Python)
- `.gitignore` — excludes `__pycache__`, `*.pyc`, `.pytest_cache`
- `STATUS.md` — this file

Scope: five guides totaling ~5,160 words across 5 docs (requirement: 3+ docs, 3000+ words). Local-first static HTML site — no install, no account, no network required.

## How to run it

Open the site in any browser:

```bash
open site/index.html
# Linux: xdg-open site/index.html
# Windows: start site/index.html
```

Print the move-in inspection checklist:

```bash
open site/checklist.html
# then Ctrl+P / Cmd+P in the browser (print styles hide nav/header)
```

Run the tests:

```bash
python3 -m pytest tests/ -q
# or without pytest:
python3 tests/test_guide.py
```

## Verification results

- `python3 -m pytest tests/ -q` — 11 passed
- `python3 tests/test_guide.py` — 11/11 passed (no pytest required)
- All docs and HTML pages exist
- 3+ docs with 3000+ words (5 docs, 5,160 words total)
- All internal HTML links resolve to existing local files
- README has a Usage section with copy-paste commands
- README credits Asdale Dynamics, LLC
- LICENSE contains the exact line `Copyright (c) 2026 Asdale Dynamics, LLC`
- No stubs, TODOs, or placeholder content
- No `.github/workflows` directory
- Checklist page includes a signature block and `@media print` styles
- No secrets, API keys, or personal data in files
- Git initialized with two plain commits, nothing pushed

## Known gaps

- Education only, not legal advice; Indiana-focused general information, not a substitute for an attorney or local legal aid.
- Content is static HTML/Markdown with no build step or search.
- Deposit return deadlines vary by jurisdiction; users must check their lease and local law.
- Not reviewed by a lawyer.
- Tests validate structure/links/words but do not render HTML visually.
