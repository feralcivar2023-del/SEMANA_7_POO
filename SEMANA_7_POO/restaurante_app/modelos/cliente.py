from dataclasses import dataclass

@dataclass
class Cliente:
    nombre: str
    correo: str
    id_cliente: int

    def mostrar_informacion(self) -> str:
        return f"Nombre: {self.nombre} | Correo: {self.correo} | ID: {self.id_cliente}"