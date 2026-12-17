from tendercheck.check import check_proposal, check_requirement
from tendercheck.documents import Proposal, load_requirements
from tendercheck.report import render


def requirement(id):
    return next(r for r in load_requirements() if r.id == id)


def test_the_flow_requirement_is_compliant_in_proposal_a():
    verdict = check_requirement(requirement("R1"), Proposal("A"))
    assert verdict.compliant
    assert verdict.explanation


def test_the_warranty_requirement_is_not_compliant_in_proposal_a():
    verdict = check_requirement(requirement("R23"), Proposal("A"))
    assert not verdict.compliant


def test_the_report_counts_the_compliant_requirements():
    report = render("A", check_proposal("A"))
    assert "21 of 30 requirements are compliant." in report
