#OLIVER ALAN MORENO GALLEGOS 250184
#Averiguar si dados dos numeros leidos del teclado, uno es divisor del otro.

a = int(input("Ingrese el primer número: "))
b = int(input("Ingrese el segundo número: "))

if a % b == 0:
    print(f"{b} es divisor de {a}")
elif b % a == 0:
    print(f"{a} es divisor de {b}")
else:
    print("Ninguno es divisor del otro")
