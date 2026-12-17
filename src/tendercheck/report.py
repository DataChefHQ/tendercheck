"""Prints the compliance report for one proposal.

Usage:
    python -m tendercheck.report A
"""

import sys

from .check import Verdict, check_proposal


def render(name: str, verdicts: list[Verdict]) -> str:
    lines = [f"# Compliance check, proposal {name}", ""]
    lines.append(f"{sum(v.compliant for v in verdicts)} of {len(verdicts)} requirements are compliant.")
    failed = [v.requirement.id for v in verdicts if not v.compliant]
    if failed:
        lines.append(f"Non-compliant: {', '.join(failed)}.")
    lines.append("")
    for verdict in verdicts:
        label = "COMPLIANT" if verdict.compliant else "NON-COMPLIANT"
        lines += [f"## {verdict.requirement.id}: {label}", "", verdict.explanation, ""]
    return "\n".join(lines)


def main() -> None:
    name = sys.argv[1]
    print(render(name, check_proposal(name)), end="")


if __name__ == "__main__":
    main()
