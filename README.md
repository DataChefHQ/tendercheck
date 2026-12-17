# tendercheck

Marlow Water buys equipment through tenders. Each tender has a specification, and each supplier answers with a proposal. Before a contract is awarded, two engineers read every proposal against the specification, requirement by requirement. It takes them about three days per proposal.

`tendercheck` is a first prototype that tries to help them. A colleague wrote it last week and ran it on proposal A. Nothing in it is decided. The approach, the prompt and the code are all open to change.

## What is here

| Path | What it is |
| --- | --- |
| `docs/specification.md` | The tender specification: site description and 30 numbered requirements |
| `docs/proposals/` | Three supplier proposals, A, B and C |
| `docs/review-notes-proposal-A.md` | One engineer's notes from a first pass over proposal A |
| `src/tendercheck/documents.py` | The specification, its requirements and the proposals |
| `src/tendercheck/check.py` | The prototype: asks a model about a proposal and returns a `Verdict` per requirement |
| `src/tendercheck/report.py` | Turns the verdicts into the report the procurement lead reads |
| `reports/proposal-A.md` | The report she was shown for proposal A. It was produced with `claude-haiku-5-5` |
| `src/tendercheck/llm.py` | A stand-in for the model client. It returns the replies a real model gave last week for proposal A. There is no model behind it |
| `tests/` | Tests for the above |

## Running it

Python 3.10 or newer. Nothing here calls a model and you do not need an API key.

```sh
uv sync
uv run pytest
uv run python -m tendercheck.report A
```

The last command reproduces `reports/proposal-A.md` from the recorded replies. Read the docstring in `src/tendercheck/llm.py` before relying on the stand-in for anything else.

Without uv: `python -m venv .venv && . .venv/bin/activate && pip install -e . pytest`.
