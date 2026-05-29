class NumerosImpares:
  def __init__(self, numero):
    self.numero = numero

  def mostrar_impares(self):
    for i in range(1, self.numero+1, 2):
      print(i, end=', ')
