from datetime import date
from pydantic import BaseModel

class TareaCreate(BaseModel):
    nombre: str
    descripcion: str
    fecha_vencimiento: date
    responsable_id: int


class TareaUpdateStatus(BaseModel):
    estado: str


class TareaResponse(BaseModel):
    id: int
    nombre: str
    descripcion: str
    fecha_vencimiento: date
    responsable_id: int
    estado: str