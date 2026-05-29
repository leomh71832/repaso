class Word:
  def __init__(self, word, letra):
    self.word = word
    self.letra = letra
    self.contador = 0

  def contar_letras(self):
    for i in range(len(self.word)):
      if self.word[i] == self.letra:
        self.contador += 1
    return self.contador

  def mostrar_resultado(self):
    print(f'La letra {self.letra} aparece {self.contador} veces en la frase')
    print(f'La frase es: {self.word}')
    print(f'La letra es: {self.letra}')