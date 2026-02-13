# Modelos SQLALchemy
from sqlalchemy import(
    Column, Integer, String, ForeingKey, Float
)
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()

class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, ForeingKey("users.id"), nullable=False)

    user = relationship("User", back_populates="orders")
    items = relationship(
        "OrderItem",
        back_populates="order",
        cascade="all, delete-orphan"
    )


class OrderItem(Base):
    __tablename__ = "order_items"

    id = Column(Integer primary_key = True)
    order_id = Column(Integer, ForeingKey("orders.id"), nullable=False)
    producto = Column(String, nullable=False)
    precio = Column(Float, nullable=False)
    cantidad = Column(Integer, nullable=False)

    order = relationship("Order", back_populates="items")


# Engine y sesion
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmarker

DATABASE_URL = "sqlite:///app.db"

engine = create_engine(DATABASE_URL, future=True)
SessionLocal = sessionmarker(bind=engine, expire_on_commit=False)


# CRUD Basico
from sqlalchemy.orm import Session

def crear_usuario(db: Session, email: str) -> User:
    user = User(email=email)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def crear_order(db: Session, user: User) -> Order:
    order = Order(user=user)
    db.add(order)
    db.commit()
    db.refresh(order)
    return order

def agregar_item(
        db: Session,
        order: Order,
        producto: str,
        precio: float,
        cantidad: int,
) -> OrderItem:
    item = OrderItem(
        order=order,
        producto=producto,
        precio=precio,
        cantidad=cantidad,
    )
    db.add(item)
    db.commit()
    db. refresh(item)
    return item

def detener_usuario(db: Session, user_id: int) -> User | None:
    return db.get(User, user_id)


# Alembic - migracion inicial
from alembic import op
import sqlalchemy as sa

revision = "001"
down_revision = None
branch_labels = None

def upgrade():
    op.create_table(
        "users",
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column("email", sa.String, nullable=False, unique=True),
    )

    op.create_table(
        "orders",
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column("user_id", sa.Integer, sa.ForeignKey("users.id")),
    )

    op.create_table(
        "orders_items",
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column("order_id", sa.Integer, sa.ForeignKey("orders.id")),
        sa.Column("producto", sa.String, nullable=False),
        sa.Column("precio", sa.Float, nullable=False),
        sa.Column("cantidad", sa.Integer, nullable=False),
    )

def downgrade():
    op.drop_table("order_items")
    op.drop_table("orders")
    op.drop_table("users")

#TEST con sqlite en memoria
import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

@pytest.fixture()
def db_session():
    engine = create_engine("sqlite:///:memory:", future=True)
    Base.metadata.create_all(engine)

    TestingSession = sessionmaker(bind=engine, expire_on_commit=False)
    session = TestingSession()

    yield session

    session.close()


# CRUD
def test_flujo_completo(db_session):
    user = crear_usuario(db_session, "test@mail.com")
    assert user.id is not None

    order = crear_order(db_session, user)
    assert order.user_id == user.id

    item = agregar_item(
        db_session,
        order,
        producto="Laptop",
        precio=1000.0,
        cantidad=2,
    )

    assert item.order_id == order.id
    assert len(order.items) == 1