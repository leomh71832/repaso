class NumeroPrimo:
  def __init__(self, numero):
    self.numero = numero

  def es_primo(self):
    for i in range(2, self.numero):
      if self.numero % i == 0:
        return False
    return True

  def mostrar_resultado(self):
    if self.es_primo():
      print(f'{self.numero} es un número primo')
    else:
      print(f'{self.numero} no es un número primo')