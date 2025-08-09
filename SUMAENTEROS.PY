#OLIVER ALAN MORENO GALLEGOS 250185
#PROGRAMA PARA SUMAR LOS NUMEROS ENTEROS DEL 1 AL 100

suma=0
for i in range (1,101):
    acum=suma
    suma+= i
    print(f"La suma de {acum}  mas {i} es: {suma}")