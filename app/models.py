# app/models.py
from pydantic import BaseModel, Field
from typing import Optional


class CalcularDescuentoRequest(BaseModel):
    """Request body para el endpoint de descuentos"""
    precio_base: float = Field(gt=0, description="Precio base del servicio")
    tiene_codigo_vip: bool = Field(default=False, description="Si el usuario tiene código VIP")
    antiguedad: int = Field(default=0, ge=0, le=120, description="Meses de antigüedad")


class CalcularDescuentoResponse(BaseModel):
    """Response del endpoint de descuentos"""
    precio_final: float
    descuento_aplicado: int
    precio_original: float
    detalles: dict


class HealthResponse(BaseModel):
    status: str
    service: str