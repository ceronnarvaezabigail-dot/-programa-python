# Problema 5: Matriz de horas trabajadas
matriz = [
    ["Ana", 8, 8, 8, 8, 8],
    ["Carlos", 9, 9, 8, 9, 9],
    ["Luisa", 7, 8, 7, 8, 7],
    ["Pedro", 8, 8, 9, 8, 10]
]

def procesar_recurso(fila):
    nombre = fila[0]
    total = sum(fila[1:])
    if total > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"
    return nombre, total, clasificacion

print("Nombre | Total Horas | Clasificación")
for recurso in matriz:
    nombre, total, clasificacion = procesar_recurso(recurso)
    print(f"{nombre} | {total} | {clasificacion}")
