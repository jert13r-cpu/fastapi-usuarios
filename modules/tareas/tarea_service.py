from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException

class TareaService:

    def __init__(self, db: AsyncSession):
        self.db = db

    async def create_tarea(self, tarea):

        query = text("""
            INSERT INTO tareas
            (
                nombre,
                descripcion,
                fecha_vencimiento,
                responsable_id,
                estado
            )
            VALUES
            (
                :nombre,
                :descripcion,
                :fecha_vencimiento,
                :responsable_id,
                'Pendiente'
            )
        """)

        await self.db.execute(query, {
            "nombre": tarea.nombre,
            "descripcion": tarea.descripcion,
            "fecha_vencimiento": tarea.fecha_vencimiento,
            "responsable_id": tarea.responsable_id
        })

        await self.db.commit()

        return {
            "message": "Tarea creada correctamente"
        }
    
    async def update_status(
        self,
        tarea_id: int,
        estado: str
    ):

        estados_validos = [
            "Pendiente",
            "En progreso",
            "Finalizada",
            "Eliminada"
        ]

        if estado not in estados_validos:
            raise HTTPException(
                status_code=400,
                detail="Estado no válido"
            )

        query = text("""
            UPDATE tareas
            SET estado = :estado
            WHERE id = :tarea_id
        """)

        result = await self.db.execute(query,{
            "estado": estado,
            "tarea_id": tarea_id
        })

        await self.db.commit()

        if result.rowcount == 0:
            raise HTTPException(
                status_code=404,
                detail="Tarea no encontrada"
            )

        return {
            "message": "Estado actualizado correctamente"
        }
    

    async def get_all_tarea(self):

        query = text("""
            SELECT
                t.id,
                t.nombre,
                t.descripcion,
                t.fecha_vencimiento,
                t.estado,
                u.id AS responsable_id,
                u.username AS responsable
            FROM tareas t
            INNER JOIN users u
                ON t.responsable_id = u.id
            ORDER BY t.id DESC
        """)

        result = await self.db.execute(query)

        return [
            dict(row._mapping)
            for row in result.fetchall()
        ]
    
    async def get_tarea_by_user(
        self,
        user_id: int
    ):

        query = text("""
            SELECT
                t.id,
                t.nombre,
                t.descripcion,
                t.fecha_vencimiento,
                t.estado,
                u.username AS responsable
            FROM tareas t
            INNER JOIN users u
                ON t.responsable_id = u.id
            WHERE u.id = :user_id
        """)

        result = await self.db.execute(
            query,
            {"user_id": user_id}
        )

        return [
            dict(row._mapping)
            for row in result.fetchall()
        ]
