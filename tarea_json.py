import json
import os

datos_iniciales = {
    "jadiazcoronado": {
        "nombres": "Juan Antonio",
        "apellidos": "Díaz Coronado",
        "edad": 19,
        "colombiano": True,
        "deportes": ["Fútbol", "Ajedrez", "Gimnasia"]
    },
    "dmlunasol": {
        "nombres": "Dorotea Maritza",
        "apellidos": "Luna Sol",
        "edad": 25,
        "colombiano": False,
        "deportes": ["Baloncesto", "Ajedrez", "Gimnasia"]
    },
    "acruzgomez": {
        "nombres": "Ana Cecilia",
        "apellidos": "Cruz Gómez",
        "edad": 22,
        "colombiano": True,
        "deportes": ["Natación", "Gimnasia"]
    },
    "fmramos": {
        "nombres": "Felipe Mauricio",
        "apellidos": "Ramos Díaz",
        "edad": 27,
        "colombiano": True,
        "deportes": ["Fútbol", "Tenis"]
    },
    "lgperez": {
        "nombres": "Laura Gabriela",
        "apellidos": "Pérez Ortiz",
        "edad": 20,
        "colombiano": False,
        "deportes": ["Baloncesto", "Ajedrez"]
    },
    "cmartinez": {
        "nombres": "Carlos Mario",
        "apellidos": "Martínez Salazar",
        "edad": 18,
        "colombiano": True,
        "deportes": ["Fútbol", "Gimnasia", "Natación"]
    },
    "mprada": {
        "nombres": "María Paula",
        "apellidos": "Prada Silva",
        "edad": 23,
        "colombiano": True,
        "deportes": ["Ajedrez", "Ciclismo", "Gimnasia"]
    }
}


def guardar_json(nombre, datos):
    with open(nombre, "w", encoding="utf-8") as f:
        json.dump(datos, f, indent=4, ensure_ascii=False)

def cargar_json(nombre):
    with open(nombre, "r", encoding="utf-8") as f:
        return json.load(f)

def inicializar_archivo():
    if not os.path.exists("personas.json"):
        guardar_json("personas.json", datos_iniciales)
        print(" Archivo 'personas.json' creado con datos iniciales.\n")


def personas_por_deporte():
    datos = cargar_json("personas.json")
    deporte = input("Ingrese el deporte a buscar: ").capitalize()
    print(f"\nPersonas que practican {deporte}:")
    encontrado = False
    for usuario, info in datos.items():
        if deporte in [d.capitalize() for d in info["deportes"]]:
            print(f"- {info['nombres']} {info['apellidos']}")
            encontrado = True
    if not encontrado:
        print(" Ninguna persona practica ese deporte.")


def personas_por_edad():
    datos = cargar_json("personas.json")
    try:
        min_edad = int(input("Edad mínima: "))
        max_edad = int(input("Edad máxima: "))
    except ValueError:
        print(" Debe ingresar números válidos.")
        return

    print(f"\nPersonas entre {min_edad} y {max_edad} años:")
    encontrado = False
    for usuario, info in datos.items():
        if min_edad <= info["edad"] <= max_edad:
            print(f"- {info['nombres']} {info['apellidos']} ({info['edad']} años)")
            encontrado = True
    if not encontrado:
        print(" Ninguna persona está en ese rango de edad.")

# 3
def crear_json_deportes():
    datos = cargar_json("personas.json")
    deportes_dict = {}
    for usuario, info in datos.items():
        for deporte in info["deportes"]:
            deportes_dict.setdefault(deporte, []).append(usuario)
    guardar_json("deportes.json", deportes_dict)
    print("\nArchivo 'deportes.json' generado correctamente.")

# 4
def coincidencias_json():
    archivo1 = input("Ingrese el nombre del primer archivo JSON: ")
    archivo2 = input("Ingrese el nombre del segundo archivo JSON: ")

    try:
        datos1 = cargar_json(archivo1)
        datos2 = cargar_json(archivo2)
    except FileNotFoundError:
        print(" Uno o ambos archivos no existen.")
        return

    coincidencias = {}
    for clave, valor in datos1.items():
        if clave in datos2 and datos2[clave] == valor:
            coincidencias[clave] = valor

    guardar_json("coincidencias.json", coincidencias)
    print("\n Archivo 'coincidencias.json' creado con las coincidencias.")

# 5
def promedio_notas():
    archivo = input("Ingrese el nombre del archivo JSON de notas: ")
    try:
        datos = cargar_json(archivo)
    except FileNotFoundError:
        print(" El archivo no existe.")
        return

    estudiante = input("Ingrese el código del estudiante: ")
    if estudiante not in datos:
        print(" Estudiante no encontrado.")
        return

    notas = datos[estudiante]
    if not isinstance(notas, list) or not notas:
        print(" Las notas deben ser una lista de números.")
        return

    promedio = sum(notas) / len(notas)
    resultado = {estudiante: promedio}
    guardar_json(f"{estudiante}_promedio.json", resultado)
    print(f"\n Promedio de {estudiante}: {promedio:.2f} guardado en '{estudiante}_promedio.json'.")



def menu():
    inicializar_archivo()

    while True:
        print("\n========= MENÚ PRINCIPAL =========")
        print("1. Buscar personas por deporte")
        print("2. Buscar personas por rango de edad")
        print("3. Generar JSON de deportes")
        print("4. Encontrar coincidencias entre dos archivos JSON")
        print("5. Calcular promedio de notas")
        print("6. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            personas_por_deporte()
        elif opcion == "2":
            personas_por_edad()
        elif opcion == "3":
            crear_json_deportes()
        elif opcion == "4":
            coincidencias_json()
        elif opcion == "5":
            promedio_notas()
        elif opcion == "6":
            print("\n👋 ¡Hasta luego!")
            break
        else:
            print(" Opción no válida.")


if __name__ == "__main__":
    menu()
