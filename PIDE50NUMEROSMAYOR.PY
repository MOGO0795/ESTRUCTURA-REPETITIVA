#OLIVER ALAN MORENO GALLEGOS 250184
#PROGRAMA PARA PEDIR 50 NUMEROS E IMPRIMIR EL MAYOR


num=float(input("Ingresa un numero para saber cual es el mayor :  "))
may=num

for i in range (2,51):
    num=float(input("Ingresa un numero para saber cual es el mayor :  "))
    if num>may:
        may=num

print(f"El numero mayor es: {may}")
