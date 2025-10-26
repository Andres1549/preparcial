from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from .. import models, schemas
from ..db import get_db

router = APIRouter(prefix="/ciudades", tags=["ciudades"])

@router.post("/", response_model=schemas.CiudadOut)
def create_ciudad(c: schemas.CiudadCreate, db: Session = Depends(get_db)):
    db_c = models.Ciudad(nombre=c.nombre, departamento=c.departamento)
    db.add(db_c)
    db.commit()
    db.refresh(db_c)
    return db_c

@router.get("/", response_model=List[schemas.CiudadOut])
def list_ciudades(db: Session = Depends(get_db), include_inactive: bool = False):
    qs = db.query(models.Ciudad)
    if not include_inactive:
        qs = qs.filter(models.Ciudad.activo == True)
    return qs.all()

@router.get("/{ciudad_id}", response_model=schemas.CiudadOut)
def get_ciudad(ciudad_id: int, db: Session = Depends(get_db)):
    c = db.query(models.Ciudad).filter(models.Ciudad.id==ciudad_id, models.Ciudad.activo==True).first()
    if not c:
        raise HTTPException(status_code=404, detail="Ciudad no encontrada")
    return c

@router.put("/{ciudad_id}", response_model=schemas.CiudadOut)
def update_ciudad(ciudad_id: int, data: schemas.CiudadUpdate, db: Session = Depends(get_db)):
    c = db.query(models.Ciudad).filter(models.Ciudad.id==ciudad_id).first()
    if not c:
        raise HTTPException(status_code=404, detail="Ciudad no encontrada")
    for k, val in data.dict(exclude_unset=True).items():
        setattr(c, k, val)
    db.add(c)
    db.commit()
    db.refresh(c)
    return c

@router.delete("/{ciudad_id}")
def delete_ciudad(ciudad_id: int, db: Session = Depends(get_db)):
    c = db.query(models.Ciudad).filter(models.Ciudad.id==ciudad_id).first()
    if not c:
        raise HTTPException(status_code=404, detail="Ciudad no encontrada")
    c.activo = False
    db.add(c)
    db.commit()
    return {"ok": True, "msg": "Ciudad desactivada (soft delete)"}
