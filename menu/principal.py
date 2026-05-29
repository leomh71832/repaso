from menu.basicos import Basicos
from menu.condicional import Condicional
from menu.ciclos import ciclos 


class Principal(object):
    def __init__(self):
        self.opcion = 0
        
    def mostrar_menu_principal(self):
        print("------MENU PRINCIPAL--------")
        print("1. Basicos")
        print("2. Condicionales")
        print("3.Ciclos")
        print("4.Salir")
        
        
    def leer_ejecutar_opcion(self):
        self.opcion = int(input("Seleccione una opcion"))
        match self.opcion:
            case 1:
                basicos =   Basicos()
                basicos.ejecutar()
            case 2:
                condicional = Condicional()
                condicional.ejecutar()
                
            case 3:
                Ciclos = ciclos()
                Ciclos.ejecutar()
                
    def ejecutar(self):
        while self.opcion != 4:
            self.mostrar_menu_principal()
            self.leer_ejecutar_opcion()
            