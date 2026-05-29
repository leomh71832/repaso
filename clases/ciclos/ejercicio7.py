import math
class tablamultiplicar(object):
  def __init__(self, numero):
    self.numero = numero

  def mostrar_tabla(self):
    print(f'Tabla del {self.numero}')
    for i in range(1, 11):
      print(f'{self.numero} x {i} = {self.numero * i}')