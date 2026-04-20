# app/main.py
from fastapi import FastAPI, HTTPException
from app.motor_descuento import MotorDescuentos
from app.models import CalcularDescuentoRequest, CalcularDescuentoResponse, HealthResponse

# Instanciar el motor de descuentos
motor = MotorDescuentos()

# Crear la aplicación FastAPI
app = FastAPI(
    title="OmniStream - Discount Service",
    description="Microservicio para cálculo de descuentos",
    version="1.0.0"
)


@app.get("/health", response_model=HealthResponse, tags=["Health"])
async def health_check():
    """Endpoint para verificar que el servicio está vivo"""
    return HealthResponse(
        status="healthy",
        service="discount-service"
    )


@app.post("/api/v1/calcular-descuento", response_model=CalcularDescuentoResponse, tags=["Descuentos"],
          responses={
        500: {
            "description": "Error interno al calcular el descuento"
        }
        })
async def calcular_descuento(request: CalcularDescuentoRequest):
    """
    Calcula el precio final aplicando descuentos por:
    - Código VIP: 20% de descuento
    - Antigüedad (≥5 meses): 10% de descuento adicional
    - Descuento máximo total: 25%
    """
    try:
        precio_final = motor.calcular(
            precio_base=request.precio_base,
            tiene_codigo_vip=request.tiene_codigo_vip,
            antiguedad=request.antiguedad
        )
        
        # Calcular descuento aplicado
        descuento_aplicado = round(((request.precio_base - precio_final) / request.precio_base) * 100)
        
        return CalcularDescuentoResponse(
            precio_final=precio_final,
            descuento_aplicado=descuento_aplicado,
            precio_original=request.precio_base,
            detalles={
                "precio_base": request.precio_base,
                "tiene_codigo_vip": request.tiene_codigo_vip,
                "antiguedad": request.antiguedad
            }
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error calculando descuento: {str(e)}")


@app.get("/api/v1/reglas", tags=["Descuentos"])
async def obtener_reglas():
    """Endpoint para consultar las reglas de descuento actuales"""
    return {
        "reglas": [
            {"nombre": "VIP", "descuento": motor.VIP_DESCUENTO, "condicion": "tiene_codigo_vip == true"},
            {"nombre": "Antigüedad", "descuento": motor.ANTIGUEDAD_DESCUENTO, "condicion": f"antiguedad >= {motor.ANTIGUEDAD_MININA}"},
            {"nombre": "Máximo", "descuento_maximo": motor.MAX_DESCUENTO}
        ]
    }