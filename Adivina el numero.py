while True:

    try:
        numero = int(input("Ingrese un numero entero (0 para salir): "))

    except:
        print("No ingreso un numero entero. El programa finalizo.")
        break

    if numero == 0:
        print("Programa finalizado.")
        break

    frase = input("Ingrese una frase: ")

    cantidad = len(frase)

    print("La cantidad de caracteres es:", cantidad)

    factorial = 1

    for i in range(1, cantidad + 1):
        factorial = factorial * i

    print("El factorial es:", factorial)

    if factorial % 2 == 0:
        print("El factorial es PAR")

    else:
        print("El factorial es IMPAR")