class Producto:
    def __init__(self, nombre: str, categoria: str, precio: float, disponible: bool = True):
        self._nombre = nombre
        self._categoria = categoria
        self._precio = precio
        self._disponible = disponible

    @property
    def nombre(self):
        return self._nombre

    @property
    def categoria(self):
        return self._categoria

    @property
    def precio(self):
        return self._precio

    @property
    def disponible(self):
        return self._disponible

    @nombre.setter
    def nombre(self, nuevo_nombre: str):
        if nuevo_nombre.strip() != "":
            self._nombre = nuevo_nombre.strip()
        else:
            raise ValueError("El nombre no puede estar vacío")

    @categoria.setter
    def categoria(self, nueva_categoria: str):
        if nueva_categoria.strip() != "":
            self._categoria = nueva_categoria.strip()
        else:
            raise ValueError("La categoría no puede estar vacía")

    @precio.setter
    def precio(self, nuevo_precio: float):
        if nuevo_precio > 0:
            self._precio = nuevo_precio
        else:
            raise ValueError("El precio debe ser mayor a 0")

    @disponible.setter
    def disponible(self, estado: bool):
        self._disponible = estado

    def mostrar_informacion(self) -> str:
        estado = "Disponible" if self.disponible else "No disponible"
        return f"Nombre: {self.nombre} | Categoría: {self.categoria} | Precio: ${self.precio:.2f} | Estado: {estado}"