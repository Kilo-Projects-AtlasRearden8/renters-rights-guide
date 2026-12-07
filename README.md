# Renters Rights Guide

A beginner manual for renters dealing with repairs, security deposits, and lease questions. Built and published by **Asdale Dynamics, LLC**.

Education only, not legal advice.

## What this is

Step-by-step guides written in plain English for first-time renters:

- **Reading Your Lease** — what to check before you sign, red flags, and questions to ask
- **Requesting Repairs** — how to ask for repairs in writing, what to document, and what to do if the landlord does not respond
- **Documenting Conditions** — move-in and move-out walkthroughs, photos, logs, and protecting your deposit
- **Security Deposit Basics** — what deposits cover, how to get yours back, and what to do if it is not returned
- **Move-In Inspection Checklist** — a printable room-by-room checklist

All guides live in `docs/` (Markdown) and `site/` (static HTML). The site is local-first: open `site/index.html` in any browser. No account, no install, no network required.

## Usage

Read the guides locally:

```bash
# Open the guide home page in your default browser
open site/index.html
# (Linux: xdg-open site/index.html   Windows: start site/index.html)
```

Or open any guide directly:

```bash
open site/lease-reading.html
open site/repairs.html
open site/documenting-conditions.html
open site/deposits.html
open site/checklist.html
```

Print the move-in checklist:

```bash
# Open the checklist and print from your browser (Ctrl+P / Cmd+P)
open site/checklist.html
```

Run the automated test suite:

```bash
python3 -m pytest tests/ -q
```

Or with plain Python (no pytest install required):

```bash
python3 tests/test_guide.py
```

Count words across all guides:

```bash
wc -w docs/*.md
```

## Contents

| File | What it covers |
|---|---|
| `docs/lease-reading.md` | Reading a lease before signing |
| `docs/repairs.md` | Requesting repairs in writing |
| `docs/documenting-conditions.md` | Move-in/move-out condition documentation |
| `docs/deposits.md` | Security deposit basics |
| `docs/checklist.md` | Printable move-in inspection checklist |
| `site/` | Static HTML version of all guides |
| `tests/test_guide.py` | Offline automated tests |
| `LICENSE` | MIT License |

## Education only, not legal advice

This guide is educational information only. It is not legal advice. Landlord-tenant law varies by state and city, and your specific lease may create different obligations. If you have a dispute with your landlord or are facing eviction, talk to a qualified attorney, your local legal aid office, or a tenant rights organization in your area.

## About

Produced by **Asdale Dynamics, LLC**, an Indiana LLC (formed October 2026) focused on beginner-friendly education, practical tools, and guides. Dylan Asdale is a registered nurse turned AI author and founder of Asdale Dynamics, LLC.

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC.
