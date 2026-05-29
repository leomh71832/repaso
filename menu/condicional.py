


from clases.condicional.ejercicio14 import NumeroPrimo
from clases.condicional.ejercicio17 import Division
from clases.condicional.ejercicio18 import Alumno
from clases.condicional.ejercicio20 import Fitness
from clases.condicional.ejercicio24 import Juego
from clases.condicional.ejercicio4 import Circunferencia


class Condicional(object):
    def __init__(self):
        self.opcion = 0
        
    def mostrar_menu_condicionales(self):
        print("------MENU CONDICIONALES--------")
        print("1. Circunferencia")
        print("2. Número primo")
        print("3. División")
        print("4. Alumno")
        print("5. Fitness")
        print("6. Juego")
        print("7. Salir")
        
    def leer_ejecutar_opcion(self):
        self.opcion = int(input("Seleccione una opcion"))
        match self.opcion:
            case 1:
                circunferencia= Circunferencia()
                circunferencia.leerDatos()
                print(circunferencia.calcularDistancia())
                
            case 2:
                numero = int(input('Ingrese un número entero: '))
                numero_primo = NumeroPrimo(numero)
                numero_primo.mostrar_resultado()
                
            case 3:
                n1 = int(input('Ingrese n1: '))
                n2 = int(input('Ingrese n2: '))
                division = Division(n1, n2)
                division.dividir()
                division.mostrar_resultado()
            
            case 4:
                nombre = input('Ingrese su nombre: ')
                sexo = input('Ingrese su sexo (mujer/hombre): ')
                alumno = Alumno(nombre, sexo)
                alumno.asignar_grupo()
                alumno.mostrar_grupo()
                
            case 5:
                programa_imc = Fitness()
                programa_imc.leer_datos()
                programa_imc.calcular_imc()
                programa_imc.interpretar_imc()
                
            case 6: 
                programa_juego = Juego()
                programa_juego.leer_datos()
                programa_juego.calcular_precio()
                
          
    def ejecutar(self):
        while self.opcion != 7:
            self.mostrar_menu_condicionales()
            self.leer_ejecutar_opcion()