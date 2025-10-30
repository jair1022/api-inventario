from inventario.app import app, db, Producto

def setup_function():
    """Se ejecuta antes de cada prueba."""
    with app.app_context():
        db.create_all()

def teardown_function():
    """Se ejecuta después de cada prueba."""
    with app.app_context():
        db.session.remove()
        db.drop_all()

def test_crear_producto():
    with app.app_context():
        client = app.test_client()
        res = client.post("/api/productos", json={"nombre": "Mouse", "precio": 50.0, "stock": 10})
        assert res.status_code == 201
        data = res.get_json()
        assert data["nombre"] == "Mouse"

def test_listar_productos_vacio():
    with app.app_context():
        client = app.test_client()
        res = client.get("/api/productos")
        assert res.status_code == 200
        assert res.get_json() == []

def test_actualizar_stock():
    with app.app_context():
        p = Producto(nombre="Teclado", precio=100.0, stock=5)
        db.session.add(p)
        db.session.commit()

        client = app.test_client()
        res = client.put(f"/api/productos/{p.id}/stock", json={"stock": 20})
        assert res.status_code == 200
        assert res.get_json()["stock"] == 20

def test_eliminar_producto():
    with app.app_context():
        p = Producto(nombre="Monitor", precio=400.0, stock=3)
        db.session.add(p)
        db.session.commit()

        client = app.test_client()
        res = client.delete(f"/api/productos/{p.id}")
        assert res.status_code == 200
