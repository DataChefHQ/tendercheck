from tendercheck.documents import Proposal, load_requirements, load_specification


def test_all_thirty_requirements_are_read_from_the_specification():
    requirements = load_requirements()
    assert [r.id for r in requirements] == [f"R{n}" for n in range(1, 31)]
    assert {r.kind for r in requirements} == {"Mandatory", "Preferred"}
    assert requirements[0].text.startswith("Each pump delivers at least 180 l/s")


def test_specification_text_includes_the_site_description():
    assert "## 2. Site" in load_specification()


def test_the_three_proposals_load():
    for name in "ABC":
        assert len(Proposal(name).text) > 5000


def test_a_proposal_is_split_at_its_headings():
    sections = Proposal("A").sections
    warranty = next(s for s in sections if s.heading == "13.4 Warranty")
    assert warranty.level == 3
    assert "24 months" in warranty.text
