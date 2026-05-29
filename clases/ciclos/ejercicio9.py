class Palabra:
  def __init__(self, palabra):
    self.palabra = palabra

  def mostrar_palabra(self):
    for i in range(10):
      print(self.palabra)