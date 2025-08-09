#OLIVER ALAN MORENO GALLEGOS 250184
#PROGRAMA PARA CALCULAR LA MEDIA ARTIMETICA DE N NUMEROS

sum=0
print("Calcularemos un promedio!")
num= int(input("Cuantos numeros vamos a sumar?:  "))

for i in range(num):
    num=float(input(F" Ingresa el {i+1} numero: "))
    sum+=num
    prom=sum/num
print(f"El promedio de tus numeros sumados es: {prom:.1f}")