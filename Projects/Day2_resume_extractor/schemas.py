
from pydantic import BaseModel, model_validator
from datetime import datetime

class WorkExperience(BaseModel):
    company: str | None = None
    role: str | None = None
    start_date: str | None = None
    end_date: str | None = None

    @model_validator(mode="after")
    def validate_dates(self):
        if self.start_date is not None and self.end_date is not None:
            start_date = datetime.strptime(self.start_date, "%Y-%m")
            end_date = datetime.strptime(self.end_date, "%Y-%m")

            if end_date < start_date:
                raise ValueError("end_date cannot be earlier than start_date")

        return self

class Education(BaseModel):
    degree: str | None = None
    institution: str | None = None
    graduation_year: int | None = None

from pydantic import BaseModel, Field


class Resume(BaseModel):
    name: str | None = None
    email: str | None = None
    skills: list[str] = Field(default_factory=list)
    work_experience: list[WorkExperience] = Field(default_factory=list)
    education: list[Education] = Field(default_factory=list)
    total_years_experience: float = Field(default=0.0, ge=0)