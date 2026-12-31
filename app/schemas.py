from typing import Annotated
from pydantic import BaseModel, ConfigDict, Field, model_validator
from datetime import datetime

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

    @model_validator(mode="after")
    def validate_update_data(self) -> "LeadUpdateSchema":
        if not self.model_fields_set:
            raise ValueError("Нет данных для обновления")

        field_labels = {
            "name": "Имя",
            "status": "Статус",
            "contact": "Контакт лида",
            "description": "Описание"
        }
        for field_name in self.model_fields_set:
            if getattr(self, field_name) is None:
                label = field_labels.get(field_name, field_name)
                raise ValueError(f"{label} не может быть пустым (null)")

        return self


class LeadResponseSchema(LeadBaseSchema):
    id: int
    name: LeadName
    contact: LeadContact
    status: LeadStatus
    description: LeadDesc
    created_at: datetime


class LeadStatsResponse(BaseModel):
    total: int
    new: int
    in_progress: int
    completed: int
    cancelled: int
    completion_rate: float


class LeadListResponse(BaseModel):
    total: int
    limit: int
    offset: int
    items: list[LeadResponseSchema]
