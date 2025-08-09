#OLIVER ALAN MORENO GALLEGOS 250184
#PROGRAMA PARA CALCULAR EL NUMERO DE MONEDAS Y LA SUMA DE LAS MONEDAS


valores = [5, 10, 20, 50]
total = 0

for valor in valores:
    cantidad = -1
    while cantidad < 0:
        try:
            cantidad = int(input(f"Ingrese la cantidad de monedas de {valor} : "))
            if cantidad < 0:
                print("La cantidad no puede ser negativa. Intente de nuevo.")
        except ValueError:
            print("Debe ingresar un número entero válido.")
            cantidad = -1
    total += cantidad * valor

print(f"\nEl total es: {total} ")
