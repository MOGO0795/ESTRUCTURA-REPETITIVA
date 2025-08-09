#OLIVER ALAN MORENO GALLEGOS 250184
#OBTEN EL PROMEDIO DE CALIFICACIONES DE N ALUMNOS


alumnos=int(input("Cuantos alumnos son?: "))
contador=0
sumacalif=0

if alumnos==0:
    print("NO HAY PROMEDIO SI NO HAY ALUMNOS")
else:
    while contador < alumnos:
        calificacion = float (input(f"Ingrese la calificacion del alumno {contador+1} : "))
        sumacalif+=calificacion
        contador+=1
    
    promcali = sumacalif / alumnos

    print()
    print("---- RESULTADOS ----")
    print(f"Numero de alumnos: {alumnos}")
    print(f"Promedio general: {promcali:.2f}")
