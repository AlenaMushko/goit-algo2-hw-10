from src.exceptions.schedule_errors import InvalidScheduleInputError
from src.models.teacher import Teacher
from src.utils.logger import Logger

logger = Logger()


def _validate_input(subjects: set[str], teachers: list[Teacher]) -> None:
    if not subjects:
        raise InvalidScheduleInputError("Subject set cannot be empty")
    if not teachers:
        raise InvalidScheduleInputError("Teacher list cannot be empty")


def _find_best_teacher(
    uncovered_subjects: set[str],
    available_teachers: list[Teacher],
) -> Teacher | None:
    best_teacher: Teacher | None = None
    best_coverage = 0

    for teacher in available_teachers:
        coverage = len(teacher.can_teach_subjects & uncovered_subjects)
        if coverage == 0:
            continue
        if best_teacher is None or coverage > best_coverage or (
            coverage == best_coverage and teacher.age < best_teacher.age
        ):
            best_teacher = teacher
            best_coverage = coverage

    return best_teacher


def create_schedule(subjects: set[str], teachers: list[Teacher]) -> list[Teacher]:
    _validate_input(subjects, teachers)

    uncovered_subjects = set(subjects)
    available_teachers = list(teachers)
    selected_teachers: list[Teacher] = []

    logger.info(
        f"Starting schedule creation for {len(subjects)} subjects "
        f"and {len(teachers)} teachers",
        title="Schedule",
    )

    while uncovered_subjects:
        best_teacher = _find_best_teacher(uncovered_subjects, available_teachers)

        if best_teacher is None:
            logger.warning(
                f"Failed to cover subjects: {', '.join(sorted(uncovered_subjects))}",
                title="Schedule",
            )
            for teacher in selected_teachers:
                teacher.assigned_subjects.clear()
            return []

        assigned = best_teacher.can_teach_subjects & uncovered_subjects
        best_teacher.assigned_subjects = set(assigned)
        uncovered_subjects -= assigned
        available_teachers.remove(best_teacher)
        selected_teachers.append(best_teacher)

    return selected_teachers
