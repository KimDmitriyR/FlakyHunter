import xml.etree.ElementTree as ET

from app.models import Outcome, TestResult


def parse_junit(xml_text: str, commit_sha: str) -> list[TestResult]:
    """Разбирает отчёт JUnit XML в список результатов тестов."""
    root = ET.fromstring(xml_text)
    results = []
    for case in root.iter("testcase"):
        name = case.get("name", "")
        classname = case.get("classname")
        if classname:
            name = f"{classname}::{name}"

        if case.find("failure") is not None or case.find("error") is not None:
            outcome = Outcome.FAILED
        elif case.find("skipped") is not None:
            outcome = Outcome.SKIPPED
        else:
            outcome = Outcome.PASSED

        duration = float(case.get("time") or 0)
        results.append(TestResult(name, outcome, commit_sha, duration))
    return results
