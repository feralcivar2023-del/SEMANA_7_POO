from modelos.producto import Producto
from modelos.cliente import Cliente

class Restaurante:
    def __init__(self):
        self._productos = []
        self._clientes = []

    def registrar_producto(self, producto: Producto):
        self._productos.append(producto)

    def listar_productos(self):
        return self._productos

    def buscar_producto(self, nombre: str):
        for p in self._productos:
            if p.nombre.lower() == nombre.lower():
                return p
        return None

    def registrar_cliente(self, cliente: Cliente):
        self._clientes.append(cliente)

    def listar_clientes(self):
        return self._clientes

    def buscar_cliente(self, id_buscar: int):
        for c in self._clientes:
            if c.id_cliente == id_buscar:
                return c
        return None