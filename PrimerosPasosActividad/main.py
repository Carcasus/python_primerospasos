
#Pintar frase por consola, pintar letra en posicion 10, pintar frase al reves
def texto():
    carta = "en un lugar de la mancha"
    print(carta)
    print(carta[10])
    print(carta[::-1])
texto()

#Mostrar division, suma de numeros, y elevado al 3 del segundo numero
def calculo():
    a = 10
    b = 5

    print(a / b)
    print(a + b)

    print(b ** 3)

calculo()

#Lista de jugadores, mostrarlos en orden alfabetico, añadir a zidane al final
def grupos():
    jugadores = ["messi", "cristiano", "pele", "maradona"]

    jugadores.sort()
    print(jugadores)
    jugadores.append("zidane")
    print(jugadores)

grupos()