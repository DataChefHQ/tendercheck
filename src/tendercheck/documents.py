"""The tender specification and the supplier proposals."""

import re
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SPECIFICATION = ROOT / "docs" / "specification.md"
PROPOSALS = ROOT / "docs" / "proposals"

_HEADING = re.compile(r"^(#{1,6})\s+(.*)$")
_ROW = re.compile(r"^\|\s*(R\d+)\s*\|\s*(Mandatory|Preferred)\s*\|\s*(.+?)\s*\|\s*$")


@dataclass(frozen=True)
class Requirement:
    id: str
    kind: str
    text: str


def load_specification(path: Path = SPECIFICATION) -> str:
    """The whole specification as text, including the site description."""
    return Path(path).read_text(encoding="utf-8")


def load_requirements(path: Path = SPECIFICATION) -> list[Requirement]:
    """The numbered requirements from the tables in section 3 of the specification."""
    requirements = []
    for line in load_specification(path).splitlines():
        match = _ROW.match(line)
        if match:
            requirements.append(Requirement(*match.groups()))
    return requirements


@dataclass
class Section:
    heading: str
    level: int
    text: str


class Proposal:
    """A supplier proposal. `name` is "A", "B" or "C"."""

    def __init__(self, name: str) -> None:
        self.name = name
        self.text = (PROPOSALS / f"proposal-{name}.md").read_text(encoding="utf-8")

    @property
    def sections(self) -> list[Section]:
        """The proposal split at its headings, in document order. Not used by the check yet."""
        sections = []
        for line in self.text.splitlines():
            match = _HEADING.match(line)
            if match:
                sections.append(Section(match.group(2), len(match.group(1)), ""))
            elif sections:
                sections[-1].text += line + "\n"
        return sections
