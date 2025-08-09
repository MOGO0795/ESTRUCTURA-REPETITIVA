#OLIVER ALAN MORENO GALLEGOS 250184
#PROGRAMA PARA MEDIR EL AUTO QUE MAS Y EL QUE MENOS CONTAMINA

mayor=0
menor= float('inf')
sumtot=0

for i in range (1,26):
    auto=float(input(f"Cual fue la contaminacion del auto {i}:  "))
    sumtot+=auto
    prom=sumtot/i

    if auto>mayor:
        mayor=auto
    if auto<menor:
        menor=auto

print(f"El mayor contaminante fue: {mayor}")
print(f"El menor contaminante fue: {menor}")
print(f"La contaminacion promedio es: {prom}")