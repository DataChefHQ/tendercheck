"""A stand-in for the model client.

There is no model behind this. `complete` has the signature the real client
has, and returns a reply that a real model gave last week for proposal A, in
the format last week's prompt asked for (verdict on the first line, then a
paragraph). It returns that format whatever your prompt asks for.

It finds the reply by looking for a requirement's text in your prompt. If it
cannot tell which requirement you are asking about, it returns a reply that is
no use to anyone, which real models also do from time to time.
"""

import json
from pathlib import Path

from .documents import load_requirements

_RECORDED = Path(__file__).with_name("recorded_replies_proposal_A.json")

UNUSABLE_REPLY = "I'm sorry, I can't tell which requirement you are asking about."


def complete(system: str, user: str) -> str:
    """Returns the recorded reply for the requirement whose text appears in `user`."""
    replies = json.loads(_RECORDED.read_text(encoding="utf-8"))
    for requirement in load_requirements():
        if requirement.text in user:
            return replies[requirement.id]
    return UNUSABLE_REPLY
