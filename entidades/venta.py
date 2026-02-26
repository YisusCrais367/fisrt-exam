from entidades.cliente import Cliente
from entidades.articul import Articulo
from datetime import datetime 

class Venta:
    def __init__(self, cliente: Cliente, articulos: list, fecha: datetime):
        self.cliente = Cliente
        self.articulos = articulos
        
        self.total = 0

    def calcular_total(self) -> float:
        self.total = 0
        for articulo in self.articulos:
            self.total += articulo.precio * articulo.cantidad
        return self.total

        
