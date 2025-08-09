#OLIVER ALAN MORENO GALLEGOS 250184
#REALIZA UN PROGRAMA QUE CALCULE LA SUMA DE LOS CUADRADOS DE LOS PRIMEROS 100 NUMEROS NATURALES

sumcua=0

for i in range(1,101):
    sumcua+= i**2
    
print(f"La suma de los cuadrados del {i-99} al {i} es: {sumcua}")