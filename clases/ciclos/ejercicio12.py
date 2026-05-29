class CuentaAtras:
  def __init__(self, numero):
    self.numero = numero

  def mostrar_cuenta_atras(self):
    for i in range(self.numero, -1, -1):
      print(i, end=', ')