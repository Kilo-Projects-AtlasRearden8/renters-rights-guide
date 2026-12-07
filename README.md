# Renters Rights Guide

A warm, plain-English beginner manual for renters dealing with repairs, security deposits, and lease questions.

Built and published by **Asdale Dynamics, LLC** — Indiana, formed October 2026.

Education only, not legal advice.

## Who this is for

You signed a lease without reading it, or you're about to. You have a leaky faucet and don't know how to ask your landlord to fix it. You're worried about getting your security deposit back when you move out.

This guide is written for first-time renters — especially college students, healthcare workers, and anyone renting their first apartment — who want clear, step-by-step help without the legalese. No condescension, no jargon, just practical steps you can follow today.

## What this is

Five beginner guides, written in plain English:

- **Reading Your Lease** — what to check before you sign, red flags to watch for, and questions to ask your landlord
- **Requesting Repairs** — how to ask for repairs in writing, what to document, and what to do if the landlord doesn't respond
- **Documenting Conditions** — move-in and move-out walkthroughs, photos, logs, and how to protect your deposit
- **Security Deposit Basics** — what deposits cover, how to get yours back, and what to do if it isn't returned
- **Move-In Inspection Checklist** — a printable room-by-room checklist to use when you move in

All guides live in `docs/` (Markdown) and `site/` (static HTML). The site is local-first: open `site/index.html` in any browser. No account, no install, no network required.

## Usage

Read the guides locally:

```bash
# Open the guide home page in your default browser
open site/index.html
# Linux: xdg-open site/index.html
# Windows: start site/index.html
```

Or open any guide directly:

```bash
open site/lease-reading.html
open site/repairs.html
open site/documenting-conditions.html
open site/deposits.html
open site/checklist.html
```

Print the move-in inspection checklist:

```bash
# Open the checklist, then print from your browser (Ctrl+P / Cmd+P)
open site/checklist.html
```

The print styles hide the navigation and header so you get a clean, usable checklist on paper.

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
| `STATUS.md` | Project status and verification results |

## Education only, not legal advice

This guide is educational information only. It is not legal advice. Landlord-tenant law varies by state and city, and your specific lease may create different obligations. If you have a dispute with your landlord or are facing eviction, talk to a qualified attorney, your local legal aid office, or a tenant rights organization in your area.

## About

Produced by **Asdale Dynamics, LLC**, an Indiana LLC (formed October 2026) focused on beginner-friendly education, books, guides, and practical tools.

Dylan Asdale is a registered nurse turned AI author and founder of Asdale Dynamics, LLC. His book *The Massive AI Manual* and hub site dylanasdale.github.io explain AI "like a friend would": plain English, step by step, never condescending.

This renters guide follows that same style — clear, warm, polished, tested, and local-first.

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC.
