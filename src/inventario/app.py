from flask import Flask, jsonify, request, abort
from flask_sqlalchemy import SQLAlchemy
from flask_paginate import get_page_args

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///inventario.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

class Producto(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    precio = db.Column(db.Float, nullable=False)
    stock = db.Column(db.Integer, nullable=False)

    def to_dict(self):
        return {"id": self.id, "nombre": self.nombre, "precio": self.precio, "stock": self.stock}

# ✅ Crear tablas al iniciar la app (nuevo método compatible con Flask 3.1)
with app.app_context():
    db.create_all()

@app.route("/api/productos", methods=["POST"])
def crear_producto():
    data = request.get_json()
    if not data or "nombre" not in data or "precio" not in data or "stock" not in data:
        abort(400, "Datos incompletos")
    producto = Producto(nombre=data["nombre"], precio=data["precio"], stock=data["stock"])
    db.session.add(producto)
    db.session.commit()
    return jsonify(producto.to_dict()), 201

@app.route("/api/productos", methods=["GET"])
def listar_productos():
    page, per_page, _ = get_page_args(page_parameter="page", per_page_parameter="per_page")
    productos = Producto.query.paginate(page=page, per_page=per_page)
    data = [p.to_dict() for p in productos.items]
    return jsonify(data)

@app.route("/api/productos/<int:id>/stock", methods=["PUT"])
def actualizar_stock(id):
    data = request.get_json()
    producto = Producto.query.get(id)
    if not producto:
        abort(404, "Producto no encontrado")
    producto.stock = data.get("stock", producto.stock)
    db.session.commit()
    return jsonify(producto.to_dict())

@app.route("/api/productos/<int:id>", methods=["DELETE"])
def eliminar_producto(id):
    producto = Producto.query.get(id)
    if not producto:
        abort(404, "Producto no encontrado")
    db.session.delete(producto)
    db.session.commit()
    return jsonify({"mensaje": "Producto eliminado correctamente"})

if __name__ == "__main__":
    app.run(debug=True)
