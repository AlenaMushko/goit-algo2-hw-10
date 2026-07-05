from src.exceptions.schedule_errors import InvalidScheduleInputError
from src.mock_data.mock_teachers import create_mock_subjects, create_mock_teachers
from src.presentation.schedule_display import ScheduleDisplay
from src.services.schedule_service import create_schedule
from src.utils.logger import Logger

logger = Logger()


if __name__ == "__main__":
    subjects = create_mock_subjects()
    teachers = create_mock_teachers()
    display = ScheduleDisplay()

    try:
        schedule = create_schedule(subjects, teachers)
    except InvalidScheduleInputError as error:
        logger.error(str(error), title="Error")
    else:
        if schedule:
            display.show_schedule(schedule)
        else:
            display.show_failure()
