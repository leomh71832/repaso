import math
class fx:
  def __init__(self):
    self.x=0
    self.mu=0
    self.sigma=0
    self.fx=0

  #lectura de datos
  def leerDatos(self):
    self.x= float(input('x='))
    self.mu= float(input("μ= "))
    self.sigma= float(input("σ= "))

  #calculo
  def calcular(self): 
    self.fx = 1 / (math.sqrt(2 * math.pi) * self.sigma) * math.exp(-0.5 * ((self.x - self.mu) / self.sigma)**2)

  #mostrar resultado
  def mostrarResultado(self):
    print(f'fx={self.fx}')
