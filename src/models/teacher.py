class Teacher:
    def __init__(
        self,
        first_name: str,
        last_name: str,
        age: int,
        email: str,
        can_teach_subjects: set[str],
    ) -> None:
        if not first_name or not last_name:
            raise ValueError("Teacher first name and last name cannot be empty")
        if age <= 0:
            raise ValueError("Teacher age must be a positive number")
        if not email:
            raise ValueError("Teacher email cannot be empty")
        if not can_teach_subjects:
            raise ValueError("Teacher must have at least one subject to teach")

        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.email = email
        self.can_teach_subjects = set(can_teach_subjects)
        self.assigned_subjects: set[str] = set()

    @property
    def full_name(self) -> str:
        return f"{self.first_name} {self.last_name}"

    def __repr__(self) -> str:
        return (
            f"Teacher({self.full_name!r}, age={self.age}, "
            f"subjects={sorted(self.can_teach_subjects)!r})"
        )
