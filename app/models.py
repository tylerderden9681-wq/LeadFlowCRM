from app.database import Model
import enum
from datetime import datetime

from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import Enum as SAEnum, func


class LeadStatus(str, enum.Enum):
    NEW = "new"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


class LeadModel(Model):
    __tablename__ = "leads"

    id: Mapped[int] = mapped_column(primary_key=True, init=False)
    name: Mapped[str]
    contact: Mapped[str]
    description: Mapped[str]
    status: Mapped[LeadStatus] = mapped_column(
        SAEnum(
            LeadStatus,
            values_callable=lambda members: [
                member.value for member in members
            ],
            create_constraint=True,
            name="lead_status"
        ),
        default=LeadStatus.NEW
    )
    created_at: Mapped[datetime] = mapped_column(
        server_default=func.current_timestamp(),
        init=False
    )
