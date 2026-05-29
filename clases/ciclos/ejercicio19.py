class Usuario:
  def __init__(self, nombre):
    self.nombre = nombre

  def saludar(self):
    print(f'¡Hola {self.nombre}!')