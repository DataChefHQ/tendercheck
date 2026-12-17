"""Checks a proposal against the specification, one requirement at a time."""

from dataclasses import dataclass

from .documents import Proposal, Requirement, load_requirements
from .llm import complete

SYSTEM = "You are an engineer at a water utility. You check supplier proposals against tender requirements."

PROMPT = """Here is a supplier proposal:

<proposal>
{proposal}
</proposal>

Does the proposal comply with this requirement?

{requirement}

Answer COMPLIANT or NON-COMPLIANT on the first line, then explain in one paragraph."""


@dataclass
class Verdict:
    requirement: Requirement
    compliant: bool
    explanation: str


def check_requirement(requirement: Requirement, proposal: Proposal) -> Verdict:
    reply = complete(SYSTEM, PROMPT.format(proposal=proposal.text, requirement=requirement.text))
    first_line, _, explanation = reply.strip().partition("\n")
    return Verdict(requirement, first_line.strip() == "COMPLIANT", explanation.strip())


def check_proposal(name: str) -> list[Verdict]:
    """Checks proposal "A", "B" or "C" against every requirement."""
    proposal = Proposal(name)
    return [check_requirement(requirement, proposal) for requirement in load_requirements()]
