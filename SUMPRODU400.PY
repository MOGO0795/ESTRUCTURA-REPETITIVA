#OLIVER ALAN MORENO GALLEGOS 250184
#SUMA Y CALCULA EL PRODUCTO DE LOS NUMEROS PARES DEL RANGO 20 A 400

suma=0
producto=1

for num in range (20,401):
    if num % 2 ==0:
        suma+= num
        producto*=num

print(f"La suma de los numeros pares es: {suma}")
print(f"El producto de los numeros pares es: {producto}")