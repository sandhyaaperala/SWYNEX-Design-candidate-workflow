
from pydantic import BaseModel
from datetime import date


class Application(BaseModel):
    application_id: str
    role: str
    status: str = "pending"
    submitted_date: date
    reviewer_role: str = "viewer"

from typing import Literal


class StatusUpdate(BaseModel):
    status: Literal["pending", "open", "closed"]
    actor_role: Literal["recruiter", "viewer"]
