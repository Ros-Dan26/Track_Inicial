# aplicar pip install fastapi uvicorn sqlalchemy pydantic python-jose passlib[bcrypt] pytest httpx

# Modelos SQLAlchemy 

from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    email = Column(String, unique=True, nullable=False)
    password_hash = Column(String, nullable=False)
    orders = relationship("Order", back_populates="user")


class Order(Base):
    __tablename__ = "orders"
    id = Column(Integer, primary_key = True)
    user_id = Column(Integer, ForeignKey("users.id"))
    user = relationship("User", back_populates="orders")


# Schemas pydantic (Validacion)

from pydantic import BaseModel, EmailStr

class UserCreate(BaseModel):
    email: EmailStr
    password: str

class OrderCreate(BaseModel):
    descripcion: str

class OrderOut(BaseModel):
    id: int
    descripcion: str

    class Config:
        orm_mode = True

# Seguridad JWT Basica

from jose import jwt 
from datetime import datetime, timedelta
from passlib.context import CryptContext

SECRET_KEY = "secret"
ALGORITHM = "HS256"

pwd_context = CryptContext(schemes=["bcrypt"])

def hash_password(password: str) -> str:
    return pwd_context.hash(password)

def verify_password(password, hash):
    return pwd_context.verify(password, hash)

def crear_token(user_id: int):
    payload = {
        "sub": str(user_id),
        "exp": datetime.utcnow() + timedelta(minutes=30)
    }
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)


# FastAPI - CRUD +login

from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm

app = FastAPI()
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")

# DB Dependency (inyectable para tests)
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

engine = create_engine("sqlite:///app.db", connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db 
    finally:
        db.close()

# Auth Helpers

def get_current_user(
        token: str = Depends(oauth2_scheme),
        db: Session = Depends(get_db)
):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id = int(payload["sub"])
    except Exception:
        raise HTTPException(status_code=401, detail="Token invalido")
    
    user = db.get(User, user_id)
    if not user:
        raise HTTPException(status_code=401)
    return user


# Login

@app.post("/login")
def login(
    form: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    user = db.query(User).filter_by(email=form.username).first()
    if not user or not verify_password(form.password, user.password_hash):
        raise HTTPException(status_code=400, detail="Credenciales invalidas")
    
    return {"access_token": crear_token(user.id), "token_type": "bearer"}

# Crud orders(protegido)
@app.post("/orders", response_model=OrderOut)
def crear_order(
    order: OrderCreate,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    nueva = Order(user=user, descripcion=order.descripcion)
    db.add(nueva)
    db.commit()
    db.refresh(nueva)
    return nueva

@app.get("/orders", response_model=list[OrderOut])
def listar_orders(
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    return db.query(Order).filter_by(user_id=user.id).all()

# Tests de integracion

import pytest 
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

#from main import app, Base, get_db

# Fixture DB en memoria

@pytest.fixture()
def client():
    engine = create_engine("sqlite:///:memory:", connect_args=("check_same_thread": False))
    TestingSession = sessionmaker(bind=engine)
    Base.metadata.create_all(engine)

    def override_db():
        db = TestingSession()
        try:
            yield db
        finally:
            db.close()

        app.dependency_overrides[get_db] = override_db
        return TestClient(app)
    
# test login crud

def test_orders_flow(client):
    #crear usuario directo en DB
    db = next(app.dependency_overrides[get_db]())
    user = User(
        email="test@mail.com",
        password_hash=hash_password("1234")
    )
    db.add(user)
    db.commit()

    #login
    res = client.post("/login", data= {
        "username": "test@mail.com",
        "password": "1234"
    })
    token = res.json()["access_token"]

    headers = {"Authorization": f"Bearer {token}"}

    #crear order
    res = client.post(
        "/orders",
        json={"descripcion": "Orden 1"},
        headers=headers
    )
    assert res.status_code == 200

    #listar
    res = client.get("/orders", headers=headers)
    assert len(res.json()) == 1

