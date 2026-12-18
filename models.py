from pydantic import BaseModel, ConfigDict, Field


class StudentCreate(BaseModel):
    model_config = ConfigDict(
        str_strip_whitespace=True,
        extra="forbid"
    )

    name: str = Field(min_length=2, max_length=100)
    age: int = Field(ge=0, le=120)


class StudentUpdate(StudentCreate):
    pass


class Student(StudentCreate):
    id: int
