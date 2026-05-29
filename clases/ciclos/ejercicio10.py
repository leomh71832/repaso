class Edad:
  def __init__(self, edad):
    self.edad = edad

  def mostrar_años(self):
    for i in range(1, self.edad+1):
      print(f'Haz cumplido {i} años')