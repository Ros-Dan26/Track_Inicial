from pydantic import BaseModel, Field, conint, confloat

class OrderIn(BaseModel):
    precio_unitario: confloat(gt=0)
    cantidad: conint(gt=0)
    descuento: confloat(ge=0, lt=1) = 0.0

class OrderOut(BaseModel):
    id: int
    total: float


