class Inversion:
  def __init__(self, cantidad, interes, años):
    self.cantidad = cantidad
    self.interes = interes
    self.años = años
    self.capital = 0

  def calcular_capital(self):
    for i in range(self.años):
      self.capital = self.cantidad * (1 + self.interes/100) ** (i+1)
      print(f'El capital obtenido en el año {i+1} es: {self.capital}')