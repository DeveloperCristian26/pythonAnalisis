sumatoria = 0
cantidad_estudiante = int(input("dame una cantidad de estudiantes: "));

for i in range(cantidad_estudiante):
    print("Es1: ",i + 1);

    notaEs = float(input("escribe nota de estudiante: "));

    if notaEs >= 3.0:
        print("aprobo");
    else:
        print("mejorar para la proxima");
    
    sumatoria = sumatoria + notaEs

promedio = sumatoria /cantidad_estudiante;
print("tu promedio es de: ",promedio)

