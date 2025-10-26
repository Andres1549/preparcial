from pydantic import BaseModel, Field
from typing import List, Optional

class VehiculoBase(BaseModel):
    placa: str = Field(..., example="ABC-123")
    modelo: Optional[str] = None
    capacidad: Optional[int] = None

class VehiculoCreate(VehiculoBase):
    pass

class VehiculoUpdate(BaseModel):
    placa: Optional[str] = None
    modelo: Optional[str] = None
    capacidad: Optional[int] = None
    activo: Optional[bool] = None

class VehiculoOut(VehiculoBase):
    id: int
    activo: bool

    class Config:
        orm_mode = True

class CiudadBase(BaseModel):
    nombre: str = Field(..., example="Bogotá")
    departamento: Optional[str] = None

class CiudadCreate(CiudadBase):
    pass

class CiudadUpdate(BaseModel):
    nombre: Optional[str] = None
    departamento: Optional[str] = None
    activo: Optional[bool] = None

class CiudadOut(CiudadBase):
    id: int
    activo: bool

    class Config:
        orm_mode = True

class RutaBase(BaseModel):
    destino_id: int = Field(..., example=1)
    ciudades_ids: List[int] = Field(..., example=[1,2,3])
    vehiculos_ids: Optional[List[int]] = Field(default_factory=list)

class RutaCreate(RutaBase):
    pass

class RutaUpdate(BaseModel):
    destino_id: Optional[int] = None
    ciudades_ids: Optional[List[int]] = None
    vehiculos_ids: Optional[List[int]] = None
    activo: Optional[bool] = None

class RutaOut(BaseModel):
    id: int
    destino: CiudadOut
    ciudades: List[CiudadOut]
    vehiculos: List[VehiculoOut]
    activo: bool

    class Config:
        orm_mode = True
