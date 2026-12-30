from typing import Annotated
from pydantic import BaseModel, ConfigDict, Field

from app.models import LeadStatus


LeadName = Annotated[str, Field(min_length=1, max_length=100)]
LeadContact = Annotated[str, Field(min_length=1, max_length=200)]
LeadDesc = Annotated[str, Field(min_length=1, max_length=300)]


class LeadBaseSchema(BaseModel):
    model_config = ConfigDict(
        str_strip_whitespace=True,
        extra="forbid"
    )


class LeadCreateSchema(LeadBaseSchema):
    name: LeadName
    contact: LeadContact
    status: LeadStatus = LeadStatus.NEW
    description: LeadDesc


class LeadUpdateSchema(LeadBaseSchema):
    name: LeadName | None = None
    contact: LeadContact | None = None
    status: LeadStatus | None = None
    description: LeadDesc | None = None
