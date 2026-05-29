class invertida:
  def leer_datos(self):
    self.frase = input('Ingrese una frase: ')

  def invertir_frase(self):
    frase_invertida = self.frase[::-1]
    print(f'La frase invertida es: {frase_invertida}')