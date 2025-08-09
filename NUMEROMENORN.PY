#OLIVER ALAN MORENO GALLEGOS 250184
#ENCUENTRA EL NUMERO MENOR EN N NUMEROS INGRESADOS

print("----ENCONTRAR EL NUMERO MENOR----")
print("Ingresa numero positivos para comparar.")
print("Para terminar, ingresa un numero negativo")

entrada= float(input("Ingresa un numero: "))

if entrada<0:
    print("No ingresaste ningun numero valido.")
else:
    nummenor=entrada
    while True:
        entrada = float(input("Ingresa otro numero: "))
        if entrada<0:
            break

        if entrada<nummenor:
            nummenor= entrada
    print(f"El numero menor es: {nummenor}") 