from app.models import Outcome
from app.parser import parse_junit

REPORT = """
<testsuites>
  <testsuite name="demo">
    <testcase classname="tests.test_demo" name="test_ok" time="0.5"/>
    <testcase classname="tests.test_demo" name="test_fail">
      <failure message="boom"/>
    </testcase>
    <testcase name="test_error"><error/></testcase>
    <testcase name="test_skip"><skipped/></testcase>
  </testsuite>
</testsuites>
"""


def test_parse_junit():
    results = parse_junit(REPORT, "abc123")

    assert [r.outcome for r in results] == [
        Outcome.PASSED,
        Outcome.FAILED,
        Outcome.FAILED,
        Outcome.SKIPPED,
    ]
    assert results[0].name == "tests.test_demo::test_ok"
    assert results[0].duration == 0.5
    assert results[1].duration == 0
    assert all(r.commit_sha == "abc123" for r in results)
