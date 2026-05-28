from pokemon import lista_pokemon               #ejercicio 1

#---------------------------------------------------------------------------------------------------------------------------------------------

def mostrar_pokemon():                           #ejercicio 2
    for i in range(len(lista_pokemon)):            

        print("Nombre:", lista_pokemon[i][0])
        print("Tipo:", lista_pokemon[i][1])
        print("Altura:", lista_pokemon[i][2])
        print("Peso:", lista_pokemon[i][3])
        print("Nivel:", lista_pokemon[i][4])
        print("Fuerza:", lista_pokemon[i][5])
        print("Region:", lista_pokemon[i][6])

        print()

#--------------------------------------------------------------------------------------------------------------------------------------------

def agregar_pokemon():                            #ejercicio 3

    nombre = input("Ingrese nombre: ")

    while nombre == "":

        nombre = input("Error. Ingrese nombre: ")

    tipo = input("Ingrese tipo: ")

    while tipo == "":

        tipo = input("Error. Ingrese tipo: ")

    altura = float(input("Ingrese altura: "))

    while altura <= 0:

        altura = float(input("Error. Ingrese altura mayor a 0: "))

    peso = float(input("Ingrese peso: "))

    while peso <= 0:

        peso = float(input("Error. Ingrese peso mayor a 0: "))

    nivel = int(input("Ingrese nivel: "))

    while nivel <= 0:

        nivel = int(input("Error. Ingrese nivel mayor a 0: "))

    fuerza_ataque = int(input("Ingrese fuerza de ataque: "))

    while fuerza_ataque <= 0:

        fuerza_ataque = int(input("Error. Ingrese fuerza mayor a 0: "))

    region = input("Ingrese region (Johto, Kanto, Sinnoh, Hoenn): ")

    while region != "Johto" and region != "Kanto" and region != "Sinnoh" and region != "Hoenn":

        region = input("Error. Ingrese region valida: ")

    nuevo_pokemon = [nombre, tipo, altura, peso, nivel, fuerza_ataque, region]

    lista_pokemon.append(nuevo_pokemon)

    print("Pokemon agregado correctamente")

#--------------------------------------------------------------------------------------------------------------------------------------------

def eliminar_pokemon():                                 #ejercicio 4

    nombre_buscado = input("Ingrese nombre del pokemon a eliminar: ")

    pokemon_encontrado = False

    for i in range(len(lista_pokemon)):

        if lista_pokemon[i][0] == nombre_buscado:

            lista_pokemon.remove(lista_pokemon[i])

            pokemon_encontrado = True

            break

    if pokemon_encontrado == True:

        print("Pokemon eliminado correctamente")

    else:

        print("No se encontro el pokemon")

#---------------------------------------------------------------------------------------------------------------------------------------------

def ordenar_pokemon():                                 #ejercicio 5

    for i in range(len(lista_pokemon) - 1):

        for j in range(i + 1, len(lista_pokemon)):

            if lista_pokemon[i][0] < lista_pokemon[j][0]:

                auxiliar = lista_pokemon[i]

                lista_pokemon[i] = lista_pokemon[j]

                lista_pokemon[j] = auxiliar

    print("Pokemones ordenados correctamente")

#---------------------------------------------------------------------------------------------------------------------------------------------

def pokemon_agua_mas_pesado():                         #ejercicio 6

    bandera = False

    for i in range(len(lista_pokemon)):

        if lista_pokemon[i][1] == "Agua":

            if bandera == False or lista_pokemon[i][3] > pokemon_mas_pesado[3]:

                pokemon_mas_pesado = lista_pokemon[i]

                bandera = True

    if bandera == True:

        print("Nombre:", pokemon_mas_pesado[0])
        print("Tipo:", pokemon_mas_pesado[1])
        print("Altura:", pokemon_mas_pesado[2])
        print("Peso:", pokemon_mas_pesado[3])
        print("Nivel:", pokemon_mas_pesado[4])
        print("Fuerza:", pokemon_mas_pesado[5])
        print("Region:", pokemon_mas_pesado[6])

    else:

        print("No hay pokemones de tipo agua")

#---------------------------------------------------------------------------------------------------------------------------------------------

def pokemon_mas_fuerte():                             #ejercicio 7

    bandera = False

    for i in range(len(lista_pokemon)):

        if bandera == False or lista_pokemon[i][5] > pokemon_fuerte[5]:

            pokemon_fuerte = lista_pokemon[i]

            bandera = True

    if bandera == True:

        print("Nombre:", pokemon_fuerte[0])
        print("Tipo:", pokemon_fuerte[1])
        print("Altura:", pokemon_fuerte[2])
        print("Peso:", pokemon_fuerte[3])
        print("Nivel:", pokemon_fuerte[4])
        print("Fuerza:", pokemon_fuerte[5])
        print("Region:", pokemon_fuerte[6])

    else:

        print("No hay pokemones")

#---------------------------------------------------------------------------------------------------------------------------------------------

def listar_por_region():                              #ejercicio 8

    region_buscada = input("Ingrese region (Kanto, Sinnoh, Kalos, Hoenn, Johto o Unova): ")

    while region_buscada != "Kanto" and region_buscada != "Sinnoh" and region_buscada != "Kalos" and region_buscada != "Hoenn" and region_buscada != "Johto" and region_buscada != "Unova":

        region_buscada = input("Error. Ingrese una region valida: ")

    pokemon_encontrado = False

    for i in range(len(lista_pokemon)):

        if lista_pokemon[i][6] == region_buscada:

            print("Nombre:", lista_pokemon[i][0])
            print("Tipo:", lista_pokemon[i][1])
            print("Altura:", lista_pokemon[i][2])
            print("Peso:", lista_pokemon[i][3])
            print("Nivel:", lista_pokemon[i][4])
            print("Fuerza:", lista_pokemon[i][5])
            print("Region:", lista_pokemon[i][6])

            pokemon_encontrado = True

    if pokemon_encontrado == False:

        print("No se encontraron pokemones de esa region")



opcion = 0

while opcion != 8:

    print("1- Mostrar pokemones")
    print("2- Agregar pokemon")
    print("3- Eliminar pokemon")
    print("4- Ordenar pokemones")
    print("5- Pokemon de agua mas pesado")
    print("6- Pokemon mas fuerte")
    print("7- Listar pokemones por region")
    print("8- Salir")

    opcion = int(input("Ingrese una opcion: "))

    match opcion:

        case 1:
            mostrar_pokemon()

        case 2:
            agregar_pokemon()

        case 3:
            eliminar_pokemon()

        case 4:
            ordenar_pokemon()

        case 5:
            pokemon_agua_mas_pesado()

        case 6:
            pokemon_mas_fuerte()

        case 7:
            listar_por_region()

        case 8:
            print("Saliendo del programa")