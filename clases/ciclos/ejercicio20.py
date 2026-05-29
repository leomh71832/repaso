class Fitness:
  def __init__(self):
    self.peso = 0.0
    self.estatura = 0.0
    self.imc = 0.0

  def leer_datos(self):
    self.peso = float(input('Ingrese su peso (en kg): '))
    self.estatura = float(input('Ingrese su estatura (en metros): '))

  def calcular_imc(self):
    if self.estatura == 0:
      print("Error: La estatura no puede ser cero.")
      self.imc = 0.0
    else:
      self.imc = round(self.peso / (self.estatura ** 2), 2)

  def interpretar_imc(self):
    print(f'Tu índice de masa corporal es {self.imc}')
    if self.imc < 18.5:
      print(f'{self.imc} -> Bajo de peso')
    elif 18.5 <= self.imc <= 24.9:
      print(f'{self.imc} -> Peso normal')
    elif 25 <= self.imc <= 29.9:
      print(f'{self.imc} -> Sobrepeso')
    elif 30 <= self.imc <= 34.9:
      print(f'{self.imc} -> Obesidad Clase I')
    elif 35 <= self.imc <= 39.9:
      print(f'{self.imc} -> Obesidad Clase II')
    else:
      print(f'{self.imc} -> Obesidad Clase III (Mórbida)')