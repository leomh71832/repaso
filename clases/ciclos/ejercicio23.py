class Panaderia:
  def __init__(self):
    self.panes = 0

  def leer_datos(self):
    self.panes = int(input('Ingrese el número de panes que no son del día: '))

  def calcular_precio(self):
    precio_pan = 3.49
    descuento = 0.6 * precio_pan
    precio_final = precio_pan - descuento
    print(f'El precio habitual de una barra de pan es: {precio_pan}€')
    print(f'El descuento que se le hace por no ser fresca es: {descuento}€')
    print(f'El coste final total es: {precio_final * self.panes}€')