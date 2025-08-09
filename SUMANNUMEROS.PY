#OLIVER ALAN MORENO GALLEGOS 250184
#REALIZA LA SUMA DE N NUMEROS INGRESADOS POR TECLADO

sum=0
n= int(input("Cuantos numeros quieres sumar?: "))

for i in range (n):
    num=int(input(f"Ingresa el numero {i+1}: "))
    sum+=num
print(f"La suma de tus numeros es: {sum}")