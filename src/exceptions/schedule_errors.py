class InvalidScheduleInputError(ValueError):
    """Raised when schedule input data is invalid."""


class ScheduleCoverageError(Exception):
    """Raised when subjects cannot be covered by available teachers."""

    def __init__(self, uncovered_subjects: set[str]) -> None:
        self.uncovered_subjects = uncovered_subjects
        subjects = ", ".join(sorted(uncovered_subjects))
        super().__init__(f"Unable to cover subjects: {subjects}")
