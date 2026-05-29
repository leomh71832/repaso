class Ahorros:
  def __init__(self):
    self.cantidad = 0.0

  def leer_datos(self):
    self.cantidad = float(input('Ingrese la cantidad de dinero depositada en la cuenta de ahorros: '))

  def calcular_ahorros(self):
    for i in range(1, 4):
      self.cantidad += self.cantidad * 0.04
      print(f'El ahorro tras {i} años es: {round(self.cantidad, 2)}')
