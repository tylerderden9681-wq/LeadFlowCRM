from fastapi import APIRouter, HTTPException
from sqlalchemy import select, update, delete

from database import SessionDep
from schemas import LeadCreateSchema, LeadUpdateSchema
from models import LeadModel

router = APIRouter(
    prefix="/leads",
    tags=["Клиенты"]
)


@router.post("")
async def create_lead(session: SessionDep, lead_data: LeadCreateSchema):
    lead_dict = LeadModel(**lead_data.model_dump())
    session.add(lead_dict)
    await session.commit()
    await session.refresh(lead_dict)

    return lead_dict


@router.get("")
async def get_all_leads(session: SessionDep):
    query = select(LeadModel)
    result = await session.execute(query)

    return result.scalars().all()


@router.get("/{lead_id}", response_model=LeadCreateSchema)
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
    update_dict = lead_data.model_dump(exclude_unset=True)

    if not update_dict:
        raise HTTPException(
            status_code=400,
            detail="Нет данных для обновления"
        )

    stmt = (
        update(LeadModel)
        .where(LeadModel.id == lead_id)
        .values(**update_dict)
    )

    result = await session.execute(stmt)

    if result.rowcount == 0:
        raise HTTPException(
            status_code=404,
            detail="Клиент не найден"
        )

    await session.commit()

    return {"ok": True}


@router.delete("/{lead_id}", status_code=204)
async def delete_lead(session: SessionDep, lead_id: int):
    stmt = delete(LeadModel).where(LeadModel.id == lead_id)
    result = await session.execute(stmt)

    if result.rowcount == 0:
        raise HTTPException(status_code=404, detail="Клиент не найден")

    await session.commit()
