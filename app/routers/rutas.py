from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from .. import models, schemas
from ..db import get_db

router = APIRouter(prefix="/rutas", tags=["rutas"])

@router.post("/", response_model=schemas.RutaOut)
def create_ruta(r: schemas.RutaCreate, db: Session = Depends(get_db)):
    # Validate destino exists and is active
    destino = db.query(models.Ciudad).filter(models.Ciudad.id==r.destino_id, models.Ciudad.activo==True).first()
    if not destino:
        raise HTTPException(status_code=400, detail="Ciudad destino no encontrada o inactiva")
    # Validate ciudades list
    ciudades = db.query(models.Ciudad).filter(models.Ciudad.id.in_(r.ciudades_ids), models.Ciudad.activo==True).all()
    if len(ciudades) != len(set(r.ciudades_ids)):
        raise HTTPException(status_code=400, detail="Alguna ciudad de la ruta no existe o está inactiva")
    ruta = models.Ruta(destino=destino)
    ruta.ciudades = ciudades
    if r.vehiculos_ids:
        vehs = db.query(models.Vehiculo).filter(models.Vehiculo.id.in_(r.vehiculos_ids), models.Vehiculo.activo==True).all()
        if len(vehs) != len(set(r.vehiculos_ids)):
            raise HTTPException(status_code=400, detail="Algún vehículo no existe o está inactivo")
        ruta.vehiculos = vehs
    db.add(ruta)
    db.commit()
    db.refresh(ruta)
    return ruta

@router.get("/", response_model=List[schemas.RutaOut])
def list_rutas(db: Session = Depends(get_db), include_inactive: bool = False):
    qs = db.query(models.Ruta)
    if not include_inactive:
        qs = qs.filter(models.Ruta.activo == True)
    return qs.all()

@router.get("/{ruta_id}", response_model=schemas.RutaOut)
def get_ruta(ruta_id: int, db: Session = Depends(get_db)):
    r = db.query(models.Ruta).filter(models.Ruta.id==ruta_id, models.Ruta.activo==True).first()
    if not r:
        raise HTTPException(status_code=404, detail="Ruta no encontrada")
    return r

@router.put("/{ruta_id}", response_model=schemas.RutaOut)
def update_ruta(ruta_id: int, data: schemas.RutaUpdate, db: Session = Depends(get_db)):
    r = db.query(models.Ruta).filter(models.Ruta.id==ruta_id).first()
    if not r:
        raise HTTPException(status_code=404, detail="Ruta no encontrada")
    payload = data.dict(exclude_unset=True)
    if 'destino_id' in payload:
        dest = db.query(models.Ciudad).filter(models.Ciudad.id==payload['destino_id'], models.Ciudad.activo==True).first()
        if not dest:
            raise HTTPException(status_code=400, detail="Ciudad destino no encontrada o inactiva")
        r.destino = dest
    if 'ciudades_ids' in payload:
        ciudades = db.query(models.Ciudad).filter(models.Ciudad.id.in_(payload['ciudades_ids']), models.Ciudad.activo==True).all()
        if len(ciudades) != len(set(payload['ciudades_ids'])):
            raise HTTPException(status_code=400, detail="Alguna ciudad de la ruta no existe o está inactiva")
        r.ciudades = ciudades
    if 'vehiculos_ids' in payload:
        vehs = db.query(models.Vehiculo).filter(models.Vehiculo.id.in_(payload['vehiculos_ids']), models.Vehiculo.activo==True).all()
        if len(vehs) != len(set(payload['vehiculos_ids'])):
            raise HTTPException(status_code=400, detail="Algún vehículo no existe o está inactivo")
        r.vehiculos = vehs
    if 'activo' in payload:
        r.activo = payload['activo']
    db.add(r)
    db.commit()
    db.refresh(r)
    return r

@router.delete("/{ruta_id}")
def delete_ruta(ruta_id: int, db: Session = Depends(get_db)):
    r = db.query(models.Ruta).filter(models.Ruta.id==ruta_id).first()
    if not r:
        raise HTTPException(status_code=404, detail="Ruta no encontrada")
    r.activo = False
    db.add(r)
    db.commit()
    return {"ok": True, "msg": "Ruta desactivada (soft delete)"}
