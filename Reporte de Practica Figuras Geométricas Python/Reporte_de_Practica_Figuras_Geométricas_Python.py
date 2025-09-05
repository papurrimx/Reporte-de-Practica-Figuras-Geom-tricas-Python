import math 
from pprint import PrettyPrinter
class figurageometricas:
    def __init__(self):
        pass
    def descripcion (self):
        return "soy una figura geometrica"
    def area (self):
        return 0

class cuadrilatero(figurageometricas):
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura
    def descripcion(self):
        return "cuadrilatero"
    def area(self):
        return self.base * self.altura

class triangulo(figurageometricas):
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura
    def descripcion(self):
        return "triangulo"
    def area(self):
        return (self.base * self.altura) / 2

class circulo(figurageometricas):
    def __init__(self, radio):
        self.radio = radio
    def descripcion(self):
        return "circulo"
    def area(self):
        return 3.1416 * (self.radio * self.radio)
        #return math.pi * (self.radio ** 2)

def main ():
    print ("seleccione una figura geometrica" )
    print ("1. cuadrilatero")
    print ("2. triangulo")
    print ("3. circulo")
    try:
        opcion = int(input("ingrese un valor del 1 al 3 : \n"))
    except ValueError:
        print ("ingrese un valor correcto")
        return
    if opcion == 1:
        try:
            base = float(input("ingrese la base del cuadrilatero: \n"))
            altura = float(input("ingrese la altura del cuadrilatero: \n"))
            figura = cuadrilatero(base, altura)
        except ValueError:
            print ("ingrese un valor correcto")
            return
    elif opcion == 2:
        try:
            base = float(input("ingrese la base del triangulo: \n"))
            altura = float(input("ingrese la altura del triangulo: \n"))
            figura = triangulo(base, altura)
        except ValueError:
            print ("ingrese un valor correcto")
            return
    elif opcion == 3:
        try:
            radio = float(input("ingrese el radio del circulo: \n"))
            figura = circulo(radio)
        except ValueError:
            print ("ingrese un valor correcto")
            return
    else:
        print("opcion valida")
        return
    print(figura.descripcion())
    print(f"el area es:{figura.area():.2f}")
if __name__ == "__main__":
    main()
