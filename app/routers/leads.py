from fastapi import APIRouter, HTTPException, Query
from sqlalchemy import select, delete, or_, func
from fastapi import status

from app.database import SessionDep
from app.schemas import (
    LeadCreateSchema, LeadUpdateSchema, LeadResponseSchema,
    LeadStatsResponse, LeadListResponse
)
from app.models import LeadModel, LeadStatus

router = APIRouter(
    prefix="/leads",
    tags=["Клиенты"]
)

PERMITTED_TRANSITIONS: tuple[tuple[LeadStatus, LeadStatus]] = (
    (LeadStatus.NEW, LeadStatus.IN_PROGRESS),
    (LeadStatus.NEW, LeadStatus.CANCELLED),
    (LeadStatus.NEW, LeadStatus.NEW),

    (LeadStatus.IN_PROGRESS, LeadStatus.COMPLETED),
    (LeadStatus.IN_PROGRESS, LeadStatus.CANCELLED),
    (LeadStatus.IN_PROGRESS, LeadStatus.IN_PROGRESS),

    (LeadStatus.COMPLETED, LeadStatus.COMPLETED),

    (LeadStatus.CANCELLED, LeadStatus.CANCELLED),
)


@router.post(
        "",
        status_code=status.HTTP_201_CREATED,
        response_model=LeadResponseSchema
    )
async def create_lead(session: SessionDep, lead_data: LeadCreateSchema):
    lead_dict = LeadModel(**lead_data.model_dump())
    session.add(lead_dict)
    await session.commit()
    await session.refresh(lead_dict)

    return lead_dict


@router.get(
        "",
        response_model=LeadListResponse,
        status_code=status.HTTP_200_OK
    )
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

    query_total = select(func.count()).select_from(query.subquery())
    total_count = await session.scalar(query_total)

    query = (
        query
        .order_by(LeadModel.id.asc())
        .limit(limit)
        .offset(offset)
    )

    result = await session.execute(query)
    leads = result.scalars().all()

    return {
        "total": total_count,
        "limit": limit,
        "offset": offset,
        "items": leads
    }


@router.get(
        "/stats",
        response_model=LeadStatsResponse,
        status_code=status.HTTP_200_OK
    )
async def get_stats(session: SessionDep):
    query = (
        select(LeadModel.status, func.count())
        .group_by(LeadModel.status)
    )
    result = await session.execute(query)

    counts = dict(result.all())

    new_count = counts.get(LeadStatus.NEW, 0)
    in_progress_count = counts.get(LeadStatus.IN_PROGRESS, 0)
    completed_count = counts.get(LeadStatus.COMPLETED, 0)
    cancelled_count = counts.get(LeadStatus.CANCELLED, 0)

    total_count = sum(counts.values())

    completion_rate = 0.0

    if total_count != 0:
        completion_rate = round(completed_count / total_count * 100, 2)

    return {
        "total": total_count,
        "new": new_count,
        "in_progress": in_progress_count,
        "completed": completed_count,
        "cancelled": cancelled_count,
        "completion_rate": completion_rate
    }


@router.get(
        "/{lead_id}",
        response_model=LeadResponseSchema,
        status_code=status.HTTP_200_OK
    )
async def get_specific_lead(session: SessionDep, lead_id: int):
    query = select(LeadModel).where(LeadModel.id == lead_id)
    result = await session.execute(query)
    lead = result.scalar_one_or_none()

    if lead is None:
        raise HTTPException(status_code=404, detail="Клиент не найден")

    return lead


@router.patch(
        "/{lead_id}",
        response_model=LeadResponseSchema,
        status_code=status.HTTP_200_OK
    )
async def update_lead_data(
    session: SessionDep,
    lead_id: int,
    lead_data: LeadUpdateSchema
):
    update_dict = lead_data.model_dump(exclude_unset=True)

    result = await session.execute(select(LeadModel).where(
        LeadModel.id == lead_id
    ))
    lead = result.scalar_one_or_none()

    if lead is None:
        raise HTTPException(status_code=404, detail="Клиент не найден")

    new_status = update_dict.get("status")
    if new_status is not None and (
        (lead.status, new_status) not in PERMITTED_TRANSITIONS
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
