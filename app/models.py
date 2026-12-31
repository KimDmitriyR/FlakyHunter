from dataclasses import dataclass
from enum import Enum


class Outcome(str, Enum):
    PASSED = "passed"
    FAILED = "failed"
    SKIPPED = "skipped"


@dataclass(frozen=True)
class TestResult:
    """Результат одного запуска одного теста."""

    __test__ = False  # чтобы pytest не принимал класс за набор тестов

    name: str
    outcome: Outcome
    commit_sha: str
    duration: float  # в секундах
