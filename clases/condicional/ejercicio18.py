class Alumno:
  def __init__(self, nombre, sexo):
    self.nombre = nombre
    self.sexo = sexo
    self.grupo = ''

  def asignar_grupo(self):
    if self.sexo == 'mujer':
      if self.nombre[0].lower() < 'm':
        self.grupo = 'A'
      else:
        self.grupo = 'B'
    elif self.sexo == 'hombre':
      if self.nombre[0].lower() > 'n':
        self.grupo = 'A'
      else:
        self.grupo = 'B'
    else:
      self.grupo = 'Indefinido' 
  def mostrar_grupo(self):
    print(f'El alumno {self.nombre} es del grupo {self.grupo}')
    print(f'El alumno {self.nombre} es del sexo {self.sexo}')
    
