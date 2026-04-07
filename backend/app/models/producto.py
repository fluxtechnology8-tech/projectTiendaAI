from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()


class Producto(Base):
    __tablename__ = "productos"

    id = Column(Integer, primary_key=True, autoincrement=True)
    nombre = Column(String(255), nullable=False)
    descripcion = Column(String(500))
    precio = Column(Float, nullable=False)
    stock = Column(Integer, nullable=False)
    categoria = Column(String(100))
    fecha_creacion = Column(DateTime, server_default=func.now())

    ventas = relationship("Venta", back_populates="producto")
    inventario = relationship("Inventario", back_populates="producto")
    logistica = relationship("Logistica", back_populates="producto")


class Venta(Base):
    __tablename__ = "ventas"

    id = Column(Integer, primary_key=True, autoincrement=True)
    producto_id = Column(Integer, ForeignKey("productos.id"))
    cantidad = Column(Integer, nullable=False)
    total = Column(Float, nullable=False)
    cliente = Column(String(255), nullable=False)
    fecha_venta = Column(DateTime, server_default=func.now())

    producto = relationship("Producto", back_populates="ventas")


class Inventario(Base):
    __tablename__ = "inventario"

    id = Column(Integer, primary_key=True, autoincrement=True)
    producto_id = Column(Integer, ForeignKey("productos.id"))
    ubicacion = Column(String(100), nullable=False)
    cantidad = Column(Integer, nullable=False)
    fecha_actualizacion = Column(DateTime, server_default=func.now())

    producto = relationship("Producto", back_populates="inventario")


class Logistica(Base):
    __tablename__ = "logistica"

    id = Column(Integer, primary_key=True, autoincrement=True)
    producto_id = Column(Integer, ForeignKey("productos.id"))
    tipo = Column(String(50), nullable=False)
    origen = Column(String(100))
    destino = Column(String(100))
    cantidad = Column(Integer, nullable=False)
    estado = Column(String(50), nullable=False)
    fecha_envio = Column(DateTime, server_default=func.now())

    producto = relationship("Producto", back_populates="logistica")