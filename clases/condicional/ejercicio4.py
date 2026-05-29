class Circunferencia:
  def __init__(self):
    self.x_centro=0
    self.y_centro=0
    self.radio=0
    self.x_punto=0
    self.y_punto=0

  def leerDatos(self):
    self.x_centro= float(input('x centro: '))
    self.y_centro= float(input('y centro: '))
    self.radio= float(input('radio: '))
    self.x_punto= float(input('x punto: '))
    self.y_punto= float(input('y punto: '))

  def calcularDistancia(self):
    self.distancia= ((self.x_punto - self.x_centro)**2 + (self.y_punto - self.y_centro)**2)**0.5
    if self.distancia== self.radio:
      self.resultado= 'El punto está sobre la circunferencia'
      return self.resultado
    elif self.distancia< self.radio:
      self.resultado= 'El punto está dentro de la circunferencia'
      return self.resultado
    else:
      self.resultado= 'El punto está fuera de la circunferencia'
      return self.resultado