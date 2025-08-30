
from beverages import Espresso, DarkRoast, HouseBlend
from condiments import Mocha, Whip, Soy, Caramel

def test1():
    result="Calculo erróneo debe costar 1.19"
    # Pedido 2test1: Un DarkRoast con caramelo debe salir 1.19.
    beverage_test1 = DarkRoast()
    beverage_test1 = Caramel(beverage_test1)  # Envolvemos con caramelo

    print(f"Pedido Test 1: {beverage_test1.get_description()} ${beverage_test1.cost():.2f}")
    if beverage_test1.cost()==1.19:
        result="Cálculo de costo correcto"
    print(f"Pedido Test 1: {result} ")
    print("------------------")

def test2():
    #Pedido test2: Un DarkRoast tamaño "Tall" con soja debe salir 1.09.
    result="Calculo erróneo debe costar 1.09"   
    beverage_test2 = DarkRoast()
    #beverage_test2.set_size("Tall")
    beverage_test2 = Soy(beverage_test2)  # Envolvemos con soja

    print(f"Pedido Test 2: {beverage_test2.get_description()} ${beverage_test2.cost():.2f}   tamaño: {beverage_test2.get_size()}")
    if beverage_test2.cost()==1.09:
        result="Cálculo de costo correcto"
    print(f"Pedido Test 2: {result} ")
    print("------------------")

def test3():
    #Pedido test3: Un DarkRoast tamaño "Grande" con soja debe salir 1.14.
    result="Calculo erróneo debe costar 1.14"   
    beverage_test3 = DarkRoast()
    beverage_test3.set_size("Grande")
    beverage_test3 = Soy(beverage_test3)  # Envolvemos con soja

    print(f"Pedido Test 4: {beverage_test3.get_description()} ${beverage_test3.cost():.2f}   tamaño: {beverage_test3.get_size()}")
    if beverage_test3.cost()==1.14:
        result="Cálculo de costo correcto"
    print(f"Pedido Test 3: {result} ")
    print("------------------")

def test4():
    #Pedido test4: Un DarkRoast tamaño "Venti" con soja debe salir 1.14.
    result="Calculo erróneo debe costar 1.19"   
    beverage_test4 = DarkRoast()
    beverage_test4.set_size("Venti")
    beverage_test4 = Soy(beverage_test4)  # Envolvemos con soja

    print(f"Pedido Test 4: {beverage_test4.get_description()} ${beverage_test4.cost():.2f}   tamaño: {beverage_test4.get_size()}")
    if beverage_test4.cost()==1.19:
        result="Cálculo de costo correcto"
    print(f"Pedido Test 4: {result} ")
    print("------------------")


def test5():
    #Pedido test4: Un Espresso (1.99) tamaño "Venti" con sojax2 debe salir 2.39.
    result="Calculo erróneo debe costar 2.39"   
    beverage_test5 = Espresso()
    beverage_test5.set_size("Venti")
    beverage_test5 = Soy(beverage_test5)  # Envolvemos con soja
    beverage_test5 = Soy(beverage_test5)  # Envolvemos con soja

    print(f"Pedido Test 5: {beverage_test5.get_description()} ${beverage_test5.cost():.2f}   tamaño: {beverage_test5.get_size()}")
    if beverage_test5.cost()==2.39:
        result="Cálculo de costo correcto"
    print(f"Pedido Test 5: {result} ")
    print("------------------")

def test6():
    #Pedido test6: se testea combinando tamaño soja y otros condimentos
    # Un Espresso (1.99) tamaño "Grande" con sojax2 debe salir +Crema+Caramelo 2.59.
    result="Calculo erróneo debe costar 2.59"  
    beverage_test6 = Espresso()
    beverage_test6.set_size("Grande")
    beverage_test6 = Soy(beverage_test6)  # Envolvemos con soja
    beverage_test6 = Soy(beverage_test6)  # Envolvemos con soja
    beverage_test6 = Whip(beverage_test6)  # Envolvemos con Crema
    beverage_test6 = Caramel(beverage_test6)  # Envolvemos con Caramelo

    print(f"Pedido Test 6: {beverage_test6.get_description()}  $ {beverage_test6.cost():.2f}   tamaño: {beverage_test6.get_size()}")
    if round(beverage_test6.cost(),2)== 2.59:
        result="Cálculo de costo correcto"
    print(f"Pedido Test 6: {result}")
    print("------------------")