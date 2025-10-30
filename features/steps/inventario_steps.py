from behave import given, when, then
from inventario.app import app, db, Producto

@given("la API está activa")
def step_api_activa(context):
    context.client = app.test_client()
    with app.app_context():
        db.create_all()

@when('creo un producto con nombre "{nombre}", precio {precio:d} y stock {stock:d}')
def step_crear_producto(context, nombre, precio, stock):
    context.response = context.client.post(
        "/api/productos",
        json={"nombre": nombre, "precio": float(precio), "stock": stock}
    )

@then("la respuesta debe tener código {codigo:d}")
def step_verificar_codigo(context, codigo):
    assert context.response.status_code == codigo

@when("solicito la lista de productos")
def step_listar_productos(context):
    context.response = context.client.get("/api/productos")

@then("debo recibir una lista en formato JSON")
def step_json(context):
    data = context.response.get_json()
    assert isinstance(data, list)
