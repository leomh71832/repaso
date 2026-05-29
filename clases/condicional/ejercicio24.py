class Juego:
  def __init__(self):
    self.edad = 0

  def leer_datos(self):
    self.edad = int(input('Ingrese su edad: '))

  def calcular_precio(self):
    if self.edad < 4:
      print('Puedes entrar gratis')
    elif 4 <= self.edad <= 18:
      print('Debes pagar 5€')
    else:
      print('Debes pagar 10€')