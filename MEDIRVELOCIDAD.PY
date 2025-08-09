#OLIVER ALAN MORENO GALLEGOS 250184
#programa para medir velocidad

V0 = 96  # velocidad inicial en m/s

print("Tiempo (s) | Altura (m)")
print("-----------------------")

for t in range(1, 9):  # de 1 a 8 inclusive
    h = V0 * t - 5 * t**2
    print(f"{t:9} | {h:10.2f}")
