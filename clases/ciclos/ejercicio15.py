class letras():
    def __init__(self, palabra):
        self.palabra = palabra

    def mostrar_letras(self):
        for i in range(len(self.palabra) - 1, -1, -1):
            print(self.palabra[i])

    def mostrar_palabra(self):
        print(self.palabra)