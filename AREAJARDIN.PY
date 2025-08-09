#OLIVER ALAN MORENO GALLEGOS 250184
#PROGRAMA PARA MEDIR AREA CON X*(15-X)


areamax = 0
mejor_x = 0

print("Valor de X\tÁrea")
for x in range(10, 15):
    area = x * (15 - x)
    print(f"{x}\t\t{area}")

    if area > areamax:
        areamax = area
        mejor_x = x

print(f"El área máxima es {areamax}, cuando X vale {mejor_x}")
