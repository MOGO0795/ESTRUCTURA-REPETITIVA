#OLIVER ALAN MORENO GALLEGOS 250184
#PROGRAMA DONDE LEA 100 NUMEROS, SUMAS POSITIVOS Y NEGATIVO Y CALCULA LA MEDIA DE CADA UNO.

sumpos=0
sumneg=0
neg=0
pos=0

for i in range (1,101):
    num=int(input(f"Ingresa el numero {i}: "))
    if num>0:
        sumpos+=num
        pos+=1
    elif num < 0:
        sumneg+=num
        neg+=1

if pos:
    print(f"\nLa media de los positivos es: {sumpos/pos}")
else:
    print (f"\nNo hubo numeros positivos")

if neg:
    print(f"\nLa media de los positivos es: {sumneg/neg}")
else:
    print (f"\nNo hubo numeros negativos")
