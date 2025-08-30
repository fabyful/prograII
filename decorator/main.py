# main.py
# Script principal para probar el patrón Decorator.

from beverages import Espresso, DarkRoast, HouseBlend
from condiments import Mocha, Whip, Soy
import test

def main():
    """
    Función principal que simula la preparación de cafés en Starbuzz.
    """
    print("Bienvenido a Starbuzz Coffee!")
    print("--- Preparando pedidos ---")

    # Pedido 1: Un Espresso simple, sin condimentos.
    beverage1 = Espresso()
    beverage1.set_size("Venti")
    print(f"Pedido 1: {beverage1.get_description()} ${beverage1.cost():.2f} tamaño: {beverage1.get_size()}")
    

    # Pedido 2: Un DarkRoast con doble Mocha y Crema.
    beverage2 = DarkRoast()
    beverage2 = Mocha(beverage2)  # Envolvemos con el primer Mocha
    beverage2 = Mocha(beverage2)  # Envolvemos con el segundo Mocha
    beverage2 = Whip(beverage2)   # Envolvemos con Crema
    print(f"Pedido 2: {beverage2.get_description()} ${beverage2.cost():.2f} tamaño: {beverage2.get_size()}")
    print("------------------")

    # Pedido 3: Un HouseBlend con Soja, Mocha y Crema.
    beverage3 = HouseBlend()
    beverage3.set_size("Venti")
    beverage3 = Soy(beverage3)
    beverage3 = Mocha(beverage3)
    beverage3 = Whip(beverage3)

    print(f"Pedido 3: {beverage3.get_description()} ${beverage3.cost():.2f} tamaño: {beverage3.get_size()}")
    print("------------------")

    # Pedido 4: Un HouseBlend con Soja, Mocha y Crema.
    beverage4 = HouseBlend()
    beverage4.set_size("Grande")
    beverage4 = Soy(beverage4)
    beverage4 = Mocha(beverage4)
    beverage4 = Whip(beverage4)
    print(f"Pedido 4: {beverage4.get_description()} ${beverage4.cost():.2f} tamaño: {beverage4.get_size()}")
    print("------------------")
    test.test1()
    test.test2()
    test.test3()
    test.test4()
    test.test5()
    test.test6()


if __name__ == "__main__":
    main()