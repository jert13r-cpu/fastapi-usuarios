from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from core.database import get_db
from modules.tareas.tarea_service import TareaService
from modules.tareas.tarea_schema import (
    TareaCreate,
    TareaUpdateStatus
)

router = APIRouter(
    prefix="/tarea",
    tags=["Tarea"]
)

# Crear tarea
@router.post("/")
async def create_tarea(
    tarea: TareaCreate,
    db: AsyncSession = Depends(get_db)
):
    service = TareaService(db)
    return await service.create_tarea(tarea)

# Ver todas las tareas
@router.get("/")
async def get_all_tarea(
    db: AsyncSession = Depends(get_db)
):
    service = TareaService(db)
    return await service.get_all_tarea()

# Ver tareas de un usuario
@router.get("/user/{user_id}")
async def get_tarea_by_user(
    user_id: int,
    db: AsyncSession = Depends(get_db)
):
    service = TareaService(db)
    return await service.get_tarea_by_user(user_id)

# Cambiar estado
@router.patch("/{tarea_id}/status")
async def update_status(
    tarea_id: int,
    body: TareaUpdateStatus,
    db: AsyncSession = Depends(get_db)
):
    service = TareaService(db)

    return await service.update_status(
        tarea_id,
        body.estado
    )