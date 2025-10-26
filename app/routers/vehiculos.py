from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from .. import models, schemas
from ..db import get_db

router = APIRouter(prefix="/vehiculos", tags=["vehiculos"])

@router.post("/", response_model=schemas.VehiculoOut)
def create_vehiculo(v: schemas.VehiculoCreate, db: Session = Depends(get_db)):
    db_v = models.Vehiculo(placa=v.placa, modelo=v.modelo, capacidad=v.capacidad)
    db.add(db_v)
    db.commit()
    db.refresh(db_v)
    return db_v

@router.get("/", response_model=List[schemas.VehiculoOut])
def list_vehiculos(db: Session = Depends(get_db), include_inactive: bool = False):
    qs = db.query(models.Vehiculo)
    if not include_inactive:
        qs = qs.filter(models.Vehiculo.activo == True)
    return qs.all()

@router.get("/{vehiculo_id}", response_model=schemas.VehiculoOut)
def get_vehiculo(vehiculo_id: int, db: Session = Depends(get_db)):
    v = db.query(models.Vehiculo).filter(models.Vehiculo.id==vehiculo_id, models.Vehiculo.activo==True).first()
    if not v:
        raise HTTPException(status_code=404, detail="Vehículo no encontrado")
    return v

@router.put("/{vehiculo_id}", response_model=schemas.VehiculoOut)
def update_vehiculo(vehiculo_id: int, data: schemas.VehiculoUpdate, db: Session = Depends(get_db)):
    v = db.query(models.Vehiculo).filter(models.Vehiculo.id==vehiculo_id).first()
    if not v:
        raise HTTPException(status_code=404, detail="Vehículo no encontrado")
    for k, val in data.dict(exclude_unset=True).items():
        setattr(v, k, val)
    db.add(v)
    db.commit()
    db.refresh(v)
    return v

@router.delete("/{vehiculo_id}")
def delete_vehiculo(vehiculo_id: int, db: Session = Depends(get_db)):
    v = db.query(models.Vehiculo).filter(models.Vehiculo.id==vehiculo_id).first()
    if not v:
        raise HTTPException(status_code=404, detail="Vehículo no encontrado")
    v.activo = False
    db.add(v)
    db.commit()
    return {"ok": True, "msg": "Vehículo desactivado (soft delete)"}
