class Division:
  def __init__(self, n1, n2):
    self.n1 = n1
    self.n2 = n2
    self.resultado = 0

  def dividir(self):
    if self.n2 == 0:
      print('Error: el divisor no puede ser cero')
    else:
      self.resultado = self.n1 / self.n2
      return self.resultado

  def mostrar_resultado(self):
    print(f'La división de {self.n1} entre {self.n2} es: {self.resultado}')