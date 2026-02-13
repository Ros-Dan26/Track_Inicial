import typer
from typing import Optional
from client import OrdersClient
from models import OrderCreate
 
app = typer.Typer(help="CLI para gestionar Orders")
 
BASE_URL = "https://api.example.com"
client = OrdersClient(BASE_URL)
 
 
@app.command()
def list():
    """
    Listar todas las órdenes
    """
    orders = client.list_orders()
    for order in orders:
        typer.echo(
            f"ID: {order.id} | "
            f"Cliente: {order.customer_name} | "
            f"Item: {order.item} | "
            f"Cantidad: {order.quantity}"
        )
 
 
@app.command()
def create(
    customer_name: str = typer.Option(..., help="Nombre del cliente"),
    item: str = typer.Option(..., help="Producto"),
    quantity: int = typer.Option(..., help="Cantidad")
):
    """
    Crear una nueva orden
    """
    order = OrderCreate(
        customer_name=customer_name,
        item=item,
        quantity=quantity
    )
    created = client.create_order(order)
    typer.echo(f"Orden creada con ID {created.id}")
 
 
@app.command()
def delete(
    order_id: int = typer.Argument(..., help="ID de la orden")
):
    """
    Borrar una orden
    """
    client.delete_order(order_id)
    typer.echo(f"Orden {order_id} eliminada correctamente")
 
 
if __name__ == "__main__":
    app()