from locust import HttpUser, task, between

class UsuarioAPI(HttpUser):
    # ⏱ Tiempo de espera entre cada petición (simula usuarios reales)
    wait_time = between(1, 3)

    def on_start(self):
        """Se ejecuta al iniciar cada usuario simulado"""
        # Petición inicial: listar productos
        self.client.get("/api/productos")

    @task(3)
    def listar_productos(self):
        """Tarea principal: listar productos"""
        self.client.get("/api/productos")

    @task(1)
    def crear_producto(self):
        """Tarea secundaria: crear productos nuevos"""
        data = {"nombre": "Cargador", "precio": 35.5, "stock": 50}
        res = self.client.post("/api/productos", json=data)
        res.raise_for_status()  # lanza error si la respuesta no fue 2xx

    @task(1)
    def actualizar_stock(self):
        """Tarea de actualización"""
        # Por simplicidad actualizamos el ID 1 (si existe)
        data = {"stock": 15}
        self.client.put("/api/productos/1/stock", json=data)
