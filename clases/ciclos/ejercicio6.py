import math
class sumatoria(object):
  def __init__(self):
    self.n=0
    self.serie=0

  def leerDatos(self):
    self.n= int(input('n='))

  def calcularSerie(self):
    self.serie = 0
    for i in range (1,self.n+1):
      self.serie += (1/3) * (1 / math.exp(i))

  def mostrarSerie(self):
    print(f'serie ={self.serie}')