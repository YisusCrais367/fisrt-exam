from entidades.cliente import Cliente   
from entidades.venta import Venta
from entidades.articul import Articulo
from datetime import datetime 


cliente = Cliente("Ricardo Milos", "ricardinmillin@gmail.com", 69)

articulo1= Articulo("papas", 4, 50.34)
articulo2 = Articulo("tomate", 7, 13.7)

Venta = Venta(Cliente, datetime.now(), articulos =[articulo1, articulo2])

venta_total = Venta.calcular_total()

print(f'Cliente:{cliente}
       fecha:{Venta.datetime.now()}
       Total:{venta_total}')