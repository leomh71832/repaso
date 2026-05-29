from clases.basicos.ejercicio1 import Recta
from clases.basicos.ejercicio2 import Distancia as Coordenadas
from clases.basicos.ejercicio3 import fx    

class Basicos(object):
    def __init__(self):
        self.opcion = 0
        
    def mostrar_menu_basicos(self):
        print("------MENU BASICO--------")  
        print("1.Pendiente de una recta")
        print("2.Distancia entre dos puntos")
        print("3.Calcular funcion")
        print("4.Salir")
        
    def leer_ejecutar_opcion(self):
        self.opcion = int(input("Seleccione una opcion"))
        match self.opcion:
            case 1:
                figura = Recta(0, 0, 0, 0)
                figura.leer_datos()
                figura.calcular_pendiente()
                figura.imprimir_pendiente()
            case 2:
                puntos = Coordenadas()
                puntos.leer_datos()
                puntos.calcular_distancia()
                puntos.imprimir_distancia()
            case 3:
                fx_instance= fx()
                fx_instance.leerDatos()
                fx_instance.calcular()
                fx_instance.mostrarResultado()
            
    def ejecutar(self):
        while self.opcion != 4:
            self.mostrar_menu_basicos()
            self.leer_ejecutar_opcion()
        
        