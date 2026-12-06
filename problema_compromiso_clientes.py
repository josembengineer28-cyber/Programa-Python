# Universidad Nacional Abierta y a Distancia (UNAD)
# Fundamentos de Programacion - Fase 5
# Estudiante: Jose Daniel Medina Barrios
# Problema 1: Nivel de compromiso de sesiones de clientes


# Funcion que calcula la clasificacion de compromiso de una sesion
def clasificar_compromiso(duracion, clics):
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


# Matriz con las sesiones: [ID del Cliente, Duracion (segundos), Clics]
sesiones = [
    ["CLI-01", 240, 12],
    ["CLI-02", 45, 5],
    ["CLI-03", 200, 2],
    ["CLI-04", 120, 6],
    ["CLI-05", 180, 8],
    ["CLI-06", 30, 1]
]

# Salida: informe con el ID del cliente y su clasificacion final
print("INFORME DE COMPROMISO DE CLIENTES")
print("---------------------------------")

for fila in sesiones:
    id_cliente = fila[0]
    duracion = fila[1]
    clics = fila[2]

    compromiso = clasificar_compromiso(duracion, clics)
    print("Cliente:", id_cliente, "- Compromiso:", compromiso)