from src.models.teacher import Teacher


def create_mock_subjects() -> set[str]:
    return {"Mathematics", "Physics", "Chemistry", "Computer Science", "Biology"}


def create_mock_teachers() -> list[Teacher]:
    return [
        Teacher(
            first_name="Oleksandr",
            last_name="Ivanenko",
            age=45,
            email="o.ivanenko@example.com",
            can_teach_subjects={"Mathematics", "Physics"},
        ),
        Teacher(
            first_name="Maria",
            last_name="Petrenko",
            age=38,
            email="m.petrenko@example.com",
            can_teach_subjects={"Chemistry"},
        ),
        Teacher(
            first_name="Serhii",
            last_name="Kovalenko",
            age=50,
            email="s.kovalenko@example.com",
            can_teach_subjects={"Computer Science", "Mathematics"},
        ),
        Teacher(
            first_name="Nataliia",
            last_name="Shevchenko",
            age=29,
            email="n.shevchenko@example.com",
            can_teach_subjects={"Biology", "Chemistry"},
        ),
        Teacher(
            first_name="Dmytro",
            last_name="Bondarenko",
            age=35,
            email="d.bondarenko@example.com",
            can_teach_subjects={"Physics", "Computer Science"},
        ),
        Teacher(
            first_name="Olena",
            last_name="Grytsenko",
            age=42,
            email="o.grytsenko@example.com",
            can_teach_subjects={"Biology"},
        ),
    ]
