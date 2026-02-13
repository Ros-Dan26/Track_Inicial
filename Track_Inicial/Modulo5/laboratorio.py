from typing import Union, Literal, TypedDict, Protocol, runtime_checkable
from dataclasses import dataclass
 
 
class UserData(TypedDict):
    id: int
    name: str
    email: str
    active: bool
 
 
PaymentMethod = Literal["credit_card", "paypal", "crypto"]
 
 
@runtime_checkable
class PaymentProcessor(Protocol):
    def process_payment(self, amount: float) -> bool:
        ...
 
 
@dataclass
class CreditCardProcessor:
    card_number: str
 
    def process_payment(self, amount: float) -> bool:
        print(f"Procesando {amount} con tarjeta {self.card_number}")
        return True
 
 
@dataclass
class PayPalProcessor:
    email: str
 
    def process_payment(self, amount: float) -> bool:
        print(f"Procesando {amount} vía PayPal ({self.email})")
        return True
 
 
def get_processor(method: PaymentMethod) -> Union[CreditCardProcessor, PayPalProcessor]:
    if method == "credit_card":
        return CreditCardProcessor("1234-5678-9012-3456")
    elif method == "paypal":
        return PayPalProcessor("user@example.com")
    else:
        raise ValueError("Método no soportado")
 
 
def make_payment(user: UserData, amount: float, method: PaymentMethod) -> bool:
    processor = get_processor(method)
 
    if not isinstance(processor, PaymentProcessor):
        raise TypeError("Procesador inválido")
 
    if not user["active"]:
        raise ValueError("Usuario inactivo")
 
    return processor.process_payment(amount)
 
 
if __name__ == "__main__":
    user: UserData = {
        "id": 1,
        "name": "Ana",
        "email": "ana@example.com",
        "active": True
    }
 
    make_payment(user, 150.0, "credit_card")