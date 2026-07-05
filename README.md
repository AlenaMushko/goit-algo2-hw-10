# goit-algo2-hw-10

University class schedule builder using a **greedy set cover algorithm**.  
The goal is to assign teachers to subjects while **minimizing the number of teachers** and covering all required subjects.

## About

The program solves the **Set Cover Problem**:

- **Universe** — a set of subjects that must be taught
- **Sets** — each teacher can cover a subset of subjects
- **Goal** — select the minimum number of teachers to cover all subjects

### Greedy strategy

On each step, the algorithm picks the teacher who can cover the **most uncovered subjects**.  
If several teachers tie, the **youngest** one is chosen.

If no teacher can cover the remaining subjects, the program reports that full coverage is impossible.

## Tech stack

| Tool | Purpose |
|------|---------|
| **Python 3.11+** | Core language |
| **Poetry** | Dependency management |
| **Colorama** | Colored log output in the terminal |
| **Rich** | Formatted schedule table (panel + table) |

## Project structure

```
goit-algo2-hw-10/
├── main.py                          # Entry point
├── pyproject.toml                   # Dependencies
└── src/
    ├── models/
    │   └── teacher.py               # Teacher domain model
    ├── services/
    │   └── schedule_service.py      # Greedy algorithm (create_schedule)
    ├── mock_data/
    │   └── mock_teachers.py         # Mock subjects and teachers
    ├── presentation/
    │   └── schedule_display.py      # Rich table output via logger
    ├── exceptions/
    │   └── schedule_errors.py       # Custom exceptions
    └── utils/
        └── logger.py                # Singleton logger with Colorama
```

## Requirements

- Python 3.11+
- [Poetry](https://python-poetry.org/)

## How to run

```bash
# Install dependencies
poetry install

# Run the program
poetry run python main.py
```

## Example output

```
▶ ... | hw-10 | INFO | [Schedule] Starting schedule creation for 5 subjects and 6 teachers
▶ ... | hw-10 | INFO | ╭─────────────────────────────── Class Schedule ───────────────────────────────╮
│  Teacher          │ Age │ Email                    │ Subjects                     │
│  Nataliia ...     │ 29  │ n.shevchenko@...         │ Biology, Chemistry           │
│  Dmytro ...       │ 35  │ d.bondarenko@...         │ Computer Science, Physics    │
│  Oleksandr ...    │ 45  │ o.ivanenko@...           │ Mathematics                  │
╰──────────────────────────────────────────────────────────────────────────────────╯
```

## Core API

### `Teacher`

| Attribute | Type | Description |
|-----------|------|-------------|
| `first_name` | `str` | First name |
| `last_name` | `str` | Last name |
| `age` | `int` | Age |
| `email` | `str` | Email |
| `can_teach_subjects` | `set[str]` | Subjects the teacher can teach |
| `assigned_subjects` | `set[str]` | Subjects assigned by the algorithm |

