# STATUS — Renters Rights Guide

## What was built

A beginner manual for renters dealing with repairs, security deposits, and lease questions, produced by Asdale Dynamics, LLC. Education only, not legal advice.

Files:
- `idea.md` — STEP 0 idea record with VERDICT: BUILD
- `docs/lease-reading.md` — reading a lease before signing
- `docs/repairs.md` — requesting repairs in writing
- `docs/documenting-conditions.md` — move-in/move-out condition documentation
- `docs/deposits.md` — security deposit basics
- `docs/checklist.md` — printable move-in inspection checklist
- `site/index.html` — guide home page
- `site/lease-reading.html`, `site/repairs.html`, `site/documenting-conditions.html`, `site/deposits.html`, `site/checklist.html` — static HTML versions of all guides
- `site/css/style.css` — shared styles, including `@media print` for the checklist
- `README.md` — overview, Usage section with copy-paste commands, credits, license
- `LICENSE` — MIT License, copyright line exactly `Copyright (c) 2026 Asdale Dynamics, LLC`
- `tests/test_guide.py` — offline automated test suite (runs with pytest or plain Python)
- `STATUS.md` — this file

Scope: five guides totaling ~5,160 words across 5 docs (requirement: 3+ docs, 3000+ words). Local-first static HTML site — no install, no account, no network required.

## How to run it

Open the site in any browser:

```bash
open site/index.html
# Linux: xdg-open site/index.html
# Windows: start site/index.html
```

Print the move-in checklist:

```bash
open site/checklist.html
# then Ctrl+P / Cmd+P in the browser
```

Run the tests:

```bash
python3 -m pytest tests/ -q
# or without pytest:
python3 tests/test_guide.py
```

## Verification results

- `python3 -m pytest tests/ -q` — 11 passed
- All docs and HTML pages exist
- 3+ docs with 3000+ words (5,160 words total)
- All internal HTML links resolve to existing local files
- README has a Usage section with copy-paste commands
- LICENSE contains the exact line `Copyright (c) 2026 Asdale Dynamics, LLC`
- README credits Asdale Dynamics, LLC
- No stubs, TODOs, or placeholder content
- No `.github/workflows` directory
- Checklist page includes a signature block and print styles

## Known gaps

- Education only, not legal advice; Indiana-focused general information, not a substitute for an attorney or local legal aid.
- Content is static HTML/Markdown with no build step or search.
- Deposit return deadlines vary by jurisdiction; users must check their lease and local law.
- Not reviewed by a lawyer.
