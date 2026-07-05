from io import StringIO

from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.text import Text

from src.models.teacher import Teacher
from src.utils.logger import Logger

logger = Logger()


class ScheduleDisplay:
    def show_schedule(self, schedule: list[Teacher]) -> None:
        output = self._render(
            Panel(
                self._build_table(schedule),
                title="[bold cyan]Class Schedule[/bold cyan]",
                border_style="bright_blue",
                padding=(1, 2),
            )
        )
        logger.info(output)

    def show_failure(self) -> None:
        message = Text(
            "Unable to cover all subjects with available teachers.",
            style="bold red",
        )
        output = self._render(Panel(message, border_style="red", padding=(1, 2)))
        logger.warning(output)

    def _render(self, renderable) -> str:
        buffer = StringIO()
        console = Console(file=buffer, force_terminal=True, width=160)
        console.print(renderable)
        return buffer.getvalue().rstrip()

    def _build_table(self, schedule: list[Teacher]) -> Table:
        table = Table(show_header=True, header_style="bold magenta")
        table.add_column("#", style="dim", width=4, justify="center")
        table.add_column("Teacher", style="cyan", width=22)
        table.add_column("Age", justify="center", width=5)
        table.add_column("Email", style="green", width=28)
        table.add_column("Subjects", style="yellow", width=36, no_wrap=False)

        for index, teacher in enumerate(schedule, start=1):
            subjects = ", ".join(sorted(teacher.assigned_subjects))
            table.add_row(
                str(index),
                teacher.full_name,
                str(teacher.age),
                teacher.email,
                subjects,
            )

        return table
