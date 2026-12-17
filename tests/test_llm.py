from tendercheck.documents import load_requirements
from tendercheck.llm import UNUSABLE_REPLY, complete


def test_returns_the_recorded_reply_for_the_requirement_in_the_prompt():
    warranty = next(r for r in load_requirements() if r.id == "R23")
    reply = complete("system", f"Does the proposal comply?\n\n{warranty.text}")
    assert reply.startswith("NON-COMPLIANT")


def test_returns_an_unusable_reply_when_no_requirement_is_recognised():
    assert complete("system", "Is this a good proposal?") == UNUSABLE_REPLY
