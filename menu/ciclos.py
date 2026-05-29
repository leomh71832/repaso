
from unittest import case

from clases.ciclos.ejercicio10 import Edad
from clases.ciclos.ejercicio11 import NumerosImpares
from clases.ciclos.ejercicio12 import CuentaAtras
from clases.ciclos.ejercicio13 import Inversion
from clases.ciclos.ejercicio16 import Word
from clases.ciclos.ejercicio19 import Usuario
from clases.ciclos.ejercicio22 import Ahorros
from clases.ciclos.ejercicio23 import Panaderia
from clases.ciclos.ejercicio25 import invertida
from clases.ciclos.ejercicio6 import sumatoria
from clases.ciclos.ejercicio5 import sumatoria
from clases.ciclos.ejercicio7 import tablamultiplicar
from clases.ciclos.ejercicio8 import TablaMultiplicar
from clases.ciclos.ejercicio9 import Palabra
from clases.condicional.ejercicio20 import Fitness  
from clases.ciclos.ejercicio15 import letras
 

class ciclos(object):
    def __init__(self):
        self.opcion = 0
        
    def mostrar_menu_ciclos(self):
        print("------MENU CICLOS--------")
        print('1. Sumatoria  enteros positivos VERCIÓN 1')
        print('2. Sumatoria  enteros positivos VERCIÓN 2')
        print('3. Tabla de multiplicar')
        print('4. Tablas de multiplicar del 1 al 10 ')
        print('5. Palabra')
        print('6. Edad')
        print('7. Números impares')
        print('8. Cuenta atrás')
        print('9. Inversión')
        print('10. invertir frase versiòn 1')
        print('11. Frase y letra')
        print('12. Saludar')
        print('13. Fitness')
        print('14. Ahorros')
        print('15. Panadería')
        print('16. Invertir frase versión 2')
        print('17. Salir')

    def leer_ejecutar_opcion(self):
        self.opcion = int(input("Seleccione una opcion"))
        match self.opcion:
            case 1:
                suma = sumatoria()
                suma.leerDatos()
                suma.calcularSerie()
                suma.mostrarSerie()
                                
            case 2:
                suma = sumatoria()
                suma.leerDatos()
                suma.calcularSerie()
                suma.mostrarSerie()
                
            case 3:
                numero = int(input('Número = '))
                tabla = tablamultiplicar(numero)
                tabla.mostrar_tabla()
            
            case 4:
                print('Tablas de multiplicar del 1 al 10 (Programación Orientada a Objetos)')
                for n in range(1, 11):
                    tabla = TablaMultiplicar(n)
                    tabla.mostrar_tabla()
                    print()
                    
            case 5:
                palabra = input('Ingrese una palabra: ')
                palabra_obj = Palabra(palabra)
                palabra_obj.mostrar_palabra()
            
            case 6:
                edad = int(input('Ingrese su edad: '))
                edad_obj = Edad(edad)
                edad_obj.mostrar_años()
            
            case 7:
                numero = int(input('Ingrese un número entero positivo: '))
                numeros_impares = NumerosImpares(numero)
                numeros_impares.mostrar_impares()
            case 8:
                numero = int(input('Ingrese un número entero positivo: '))
                cuenta_atras = CuentaAtras(numero)
                cuenta_atras.mostrar_cuenta_atras()
            case 9:
                cantidad = float(input('Ingrese la cantidad a invertir: '))
                interes = float(input('Ingrese el interés anual: '))
                años = int(input('Ingrese el número de años: '))
                inversion = Inversion(cantidad, interes, años)
                inversion.calcular_capital()
            case 10:
                palabra = input('Ingrese una palabra: ')
                palabra_obj = letras(palabra)
                palabra_obj.mostrar_letras()
                palabra_obj.mostrar_palabra()
            case 11:
                word = input('Ingrese una frase: ')
                letra = input('Ingrese una letra: ')
                palabra_obj = Word(word, letra)
                palabra_obj.contar_letras()
                palabra_obj.mostrar_resultado()
            case 12:
                nombre = input('Ingrese su nombre: ')
                usuario = Usuario(nombre)
                usuario.saludar()

            case 13:
                programa_imc = Fitness()
                programa_imc.leer_datos()
                programa_imc.calcular_imc()
                programa_imc.interpretar_imc()
            case 14:
                programa_ahorros = Ahorros()
                programa_ahorros.leer_datos()
                programa_ahorros.calcular_ahorros()
            case 15:
                programa_panaderia = Panaderia()
                programa_panaderia.leer_datos()
                programa_panaderia.calcular_precio()
            case 16:
                programa_invertida = invertida()
                programa_invertida.leer_datos()
                programa_invertida.invertir_frase()    
                
    def ejecutar(self):
        while self.opcion != 17:
            self.mostrar_menu_ciclos()
            self.leer_ejecutar_opcion()
            