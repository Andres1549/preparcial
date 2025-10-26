from sqlalchemy import Column, Integer, String, Boolean, ForeignKey, Table
from sqlalchemy.orm import relationship
from .db import Base

vehiculo_ruta = Table(
    "vehiculo_ruta",
    Base.metadata,
    Column("vehiculo_id", Integer, ForeignKey("vehiculos.id"), primary_key=True),
    Column("ruta_id", Integer, ForeignKey("rutas.id"), primary_key=True),
)

ruta_ciudad = Table(
    "ruta_ciudad",
    Base.metadata,
    Column("ruta_id", Integer, ForeignKey("rutas.id"), primary_key=True),
    Column("ciudad_id", Integer, ForeignKey("ciudades.id"), primary_key=True),
)

class Vehiculo(Base):
    __tablename__ = "vehiculos"
    id = Column(Integer, primary_key=True, index=True)
    placa = Column(String, unique=True, index=True, nullable=False)
    capacidad = Column(Integer, nullable=True)
    activo = Column(Boolean, default=True, nullable=False)

    rutas = relationship("Ruta", secondary=vehiculo_ruta, back_populates="vehiculos")

class Ciudad(Base):
    __tablename__ = "ciudades"
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, nullable=False, unique=True, index=True)
    activo = Column(Boolean, default=True, nullable=False)

    rutas = relationship("Ruta", secondary=ruta_ciudad, back_populates="ciudades")

class Ruta(Base):
    __tablename__ = "rutas"
    id = Column(Integer, primary_key=True, index=True)
    destino_id = Column(Integer, ForeignKey("ciudades.id"), nullable=False)
    activo = Column(Boolean, default=True, nullable=False)

    destino = relationship("Ciudad", foreign_keys=[destino_id])
    ciudades = relationship("Ciudad", secondary=ruta_ciudad, back_populates="rutas")
    vehiculos = relationship("Vehiculo", secondary=vehiculo_ruta, back_populates="rutas")
