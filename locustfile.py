from locust import HttpUser, task, between

class UsuarioAPI(HttpUser):
    wait_time = between(1, 3)

    def on_start(self):
        """Se ejecuta cuando cada usuario virtual comienza la simulación"""
        self.client.get("/api/productos")

    @task(3)
    def listar_productos(self):
        """Simula que los usuarios consultan la lista de productos"""
        self.client.get("/api/productos")

    @task(1)
    def crear_producto(self):
        """Simula que algunos usuarios crean productos nuevos"""
        data = {"nombre": "Cargador", "precio": 35.5, "stock": 50}
        res = self.client.post("/api/productos", json=data)
        res.raise_for_status()

    @task(1)
    def actualizar_stock(self):
        """Simula la actualización del stock"""
        data = {"stock": 20}
        self.client.put("/api/productos/1/stock", json=data)
