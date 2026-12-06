from beanie import Document


class Student(Document):
    name: str
    class_name: str
    stream: str | None = None

    class Settings:
        name = "students"
