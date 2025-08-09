#OLIVER ALAN MORENO GALLEGOS 250184
#ENCONTRAR EL NUMERO MAYOR DE N NUMEROS INGRESADOS

print("----ENCONTRAR EL NUMERO MAYOR----")
print("Ingresa numero positivos para comparar.")
print("Para terminar, ingresa un numero negativo")

entrada= float(input("Ingresa un numero: "))

if entrada<0:
    print("No ingresaste ningun numero valido.")
else:
    nummayor=entrada
    while True:
        entrada = float(input("Ingresa otro numero: "))
        if entrada<0:
            break

        if entrada>nummayor:
            nummayor= entrada
    print(f"El numero mayor es: {nummayor}") 