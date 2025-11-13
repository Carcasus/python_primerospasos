#Muestra en pantalla el cociente entero de dividir 27 entre 2
print(27 // 2)
#Muestra en pantalla el resto de la division entre 12 y 3
print(12 % 3)
#Muestra cuanto es 2 elevado a 8
print(2**8)


#Crea una variable llamada ciudad y guardas Madrid
ciudad = "Madrid"

#Pinta la ciudad tres veces en pantalla
print(ciudad*3)

#Muestra la frase, la capita els Madrid.. concatenando la variable
print("la capital es " + ciudad)

#Muestra la letra en la posicion 4 de la variable ciudad
print(ciudad[4])


def lista():
    #Crea un grupo / lista con francia, italia, alemania y portugal
    paises = ["francia", "italia", "alemania", "portugal"]
    #Muestra en pantalla italia
    print(paises[1])
    #Añade suiza al final de la lista
    paises.append("suiza")
    #Elimina portugal de la lista
    paises.remove("portugal")
    #Vuelve a pintar la lista
    print(paises)
    #Vuelve a pintar la lista ordenada alfabeticamente
    paises.sort()
    print(paises)

lista()


#Crea una nueva funcion llamada operaciones
def operaciones():
#En esta funcion hay una lista con los numeros 10, 20, 30, 40 y 50
    numeros = [10, 20, 30, 40, 50]
#Muestra en pantalla el numero 30
    print(numeros[2])
#Dale la vuelta a la lista
    numeros.reverse()
#Vuelve a pintar la lista en pantalla
    print(numeros)
#Elimina el numero 40 y muestra la lista final
    numeros.remove(40)
    print(numeros)

operaciones()


def bucles():
    a, b = 2,5 #Asignacion multiple de variables
    while a < 10: #Condicion
        print(a)
        a+=1 #Incrementa a en 1

bucles()


#Crear una funcion llamada numeroshasta100
#Crea una variable con el valor 10
#Pinta por pantalla los numeros desde 10 hasta 100 incluido
#debes usar bucles, utiliza while
def numeroshasta100():
    numeros = 10
    while numeros <= 100:
        print(numeros)
        numeros += 10

numeroshasta100()