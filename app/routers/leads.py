from fastapi import APIRouter, HTTPException, Query
from sqlalchemy import select, delete, or_, func

from app.database import SessionDep
from app.schemas import (
    LeadCreateSchema, LeadUpdateSchema, LeadResponseSchema,
    LeadStatsResponse
)
from app.models import LeadModel, LeadStatus

router = APIRouter(
    prefix="/leads",
    tags=["Клиенты"]
)

FORBIDDEN_TRANSITIONS: set[tuple[LeadStatus, LeadStatus]] = (
    (LeadStatus.NEW, LeadStatus.COMPLETED),
    (LeadStatus.COMPLETED, LeadStatus.NEW),
    (LeadStatus.CANCELLED, LeadStatus.COMPLETED),
    (LeadStatus.COMPLETED, LeadStatus.CANCELLED),
    (LeadStatus.COMPLETED, LeadStatus.IN_PROGRESS),
    (LeadStatus.CANCELLED, LeadStatus.IN_PROGRESS),
    (LeadStatus.CANCELLED, LeadStatus.NEW),
    (LeadStatus.IN_PROGRESS, LeadStatus.NEW)
)


@router.post("")
async def create_lead(session: SessionDep, lead_data: LeadCreateSchema):
    lead_dict = LeadModel(**lead_data.model_dump())
    session.add(lead_dict)
    await session.commit()
    await session.refresh(lead_dict)

    return lead_dict


@router.get("")
async def get_all_leads(
    session: SessionDep,
    status: LeadStatus = None,
    search: str = None,
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
):
    query = select(LeadModel)

    if status is not None:
        query = query.where(LeadModel.status == status)

    if search:
        query = query.where(
            or_(
                LeadModel.name.ilike(f"%{search}%"),
                LeadModel.contact.ilike(f"%{search}%"),
            )
        )

    query = (
        query
        .order_by(LeadModel.id.asc())
        .limit(limit)
        .offset(offset)
    )
    result = await session.execute(query)

    query_total = select(func.count()).select_from(LeadModel)
    total_count = await session.scalar(query_total)
    leads = result.scalars().all()

    return {
        "total": total_count,
        "limit": limit,
        "offset": offset,
        "items": leads
    }


@router.get("/stats", response_model=LeadStatsResponse)
async def get_stats(session: SessionDep):
    total_q = select(func.count()).select_from(LeadModel)
    new_q = select(func.count()).select_from(LeadModel).where(
        LeadModel.status == "new"
    )
    in_progress_q = select(func.count()).select_from(LeadModel).where(
        LeadModel.status == "in_progress"
    )
    completed_q = select(func.count()).select_from(LeadModel).where(
        LeadModel.status == "completed"
    )
    cancalled_q = select(func.count()).select_from(LeadModel).where(
        LeadModel.status == "cancelled"
    )

    total_count = await session.scalar(total_q)
    new_count = await session.scalar(new_q)
    in_progress_count = await session.scalar(in_progress_q)
    completed_count = await session.scalar(completed_q)
    cancalled_count = await session.scalar(cancalled_q)

    completion_rate = 0
    if total_count != 0:
        completion_rate = completed_count / total_count * 100

    return {
        "total": total_count,
        "new": new_count,
        "in_progress": in_progress_count,
        "completed": completed_count,
        "cancelled": cancalled_count,
        "completion_rate": completion_rate
    }


@router.get("/{lead_id}", response_model=LeadResponseSchema)
async def get_specific_lead(session: SessionDep, lead_id: int):
    query = select(LeadModel).where(LeadModel.id == lead_id)
    result = await session.execute(query)
    lead = result.scalar_one_or_none()

    if lead is None:
        raise HTTPException(status_code=404, detail="Клиент не найден")

    return lead


@router.patch("/{lead_id}")
async def update_lead_data(
    session: SessionDep,
    lead_id: int,
    lead_data: LeadUpdateSchema
):
    if not lead_data.model_fields_set:
        raise HTTPException(
            status_code=400,
            detail="Нет данных для обновления"
        )

    if "name" in lead_data.model_fields_set and lead_data.name is None:
        raise HTTPException(
            status_code=400,
            detail="Имя не может быть пустым (null)"
        )

    if "status" in lead_data.model_fields_set and lead_data.status is None:
        raise HTTPException(
            status_code=400,
            detail="Статус не может быть пустым (null)"
        )

    if "contact" in lead_data.model_fields_set and lead_data.contact is None:
        raise HTTPException(
            status_code=400,
            detail="Контакт лида не может быть пустым (null)"
        )

    if "description" in lead_data.model_fields_set and (
        lead_data.description is None
    ):
        raise HTTPException(
            status_code=400,
            detail="Описание не может быть пустым (null)"
        )

    update_dict = lead_data.model_dump(exclude_unset=True)

    result = await session.execute(select(LeadModel).where(
        LeadModel.id == lead_id
    ))
    lead = result.scalar_one_or_none()

    if lead is None:
        raise HTTPException(status_code=404, detail="Клиент не найден")

    new_status = update_dict.get("status")
    if new_status is not None and (
        (lead.status, new_status) in FORBIDDEN_TRANSITIONS
    ):
        raise HTTPException(
            status_code=409,
            detail=f"Переход из '{lead.status}' в '{new_status}'"
        )

    for field, value in update_dict.items():
        setattr(lead, field, value)

    await session.commit()
    await session.refresh(lead)

    return lead


@router.delete("/{lead_id}", status_code=204)
async def delete_lead(session: SessionDep, lead_id: int):
    stmt = delete(LeadModel).where(LeadModel.id == lead_id)
    result = await session.execute(stmt)

    if result.rowcount == 0:
        raise HTTPException(status_code=404, detail="Клиент не найден")

    await session.commit()
