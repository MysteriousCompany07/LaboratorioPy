import csv
import os
from datetime import date, datetime
from tabulate import tabulate

ARCHIVO_CSV = "registro_personas.csv"

CAMPOS = [
    'id','cedula','nombre','apellido','sexo','fecha_nacimiento','edad','ocupacion',
    'empresa','tipo_contrato','es_asegurado','tipo_sangre','direccion',
    'telefono_residencial','telefono_celular'
]

#----------------------------------------------------------
# FUNCIONES AUXILIARES
#----------------------------------------------------------

def calcular_edad(fecha_nacimiento_str):
    """Calcula la edad a partir de la fecha YYYY-MM-DD."""
    try:
        fecha_nacimiento = datetime.strptime(fecha_nacimiento_str, '%Y-%m-%d').date()
    except ValueError:
        return None

    hoy = date.today()
    edad = hoy.year - fecha_nacimiento.year

    if (hoy.month, hoy.day) < (fecha_nacimiento.month, fecha_nacimiento.day):
        edad -= 1

    return edad


def inicializar_csv():
    """Crea el archivo CSV con encabezados si no existe."""
    if not os.path.exists(ARCHIVO_CSV):
        with open(ARCHIVO_CSV, 'w', newline='', encoding='utf-8') as archivo:
            writer = csv.DictWriter(archivo, fieldnames=CAMPOS)
            writer.writeheader()
        print(f"Archivo '{ARCHIVO_CSV}' creado con éxito.")


def obtener_datos():
    """Lee todos los registros del archivo CSV."""
    datos = []
    try:
        with open(ARCHIVO_CSV, 'r', newline='', encoding='utf-8') as archivo:
            reader = csv.DictReader(archivo)
            datos = list(reader)
    except FileNotFoundError:
        pass
    return datos


def obtener_siguiente_id(datos):
    """Devuelve el próximo ID disponible."""
    if not datos:
        return 1
    ids = [int(p['id']) for p in datos if p['id'].isdigit()]
    return max(ids) + 1


#----------------------------------------------------------
# CRUD
#----------------------------------------------------------

def crear_registros():
    inicializar_csv()
    datos = obtener_datos()
    nuevo_id = obtener_siguiente_id(datos)

    print("\n--- Inserción de nuevo registro ---")

    registro = {}
    registro['id'] = str(nuevo_id)
    registro['cedula'] = input("Cédula: ")
    registro['nombre'] = input("Nombre: ")
    registro['apellido'] = input("Apellido: ")
    registro['sexo'] = input("Sexo: ")
    registro['ocupacion'] = input("Ocupación: ")
    registro['empresa'] = input("Empresa: ")
    registro['tipo_contrato'] = input("Tipo de contrato: ")
    registro['es_asegurado'] = input("¿Es asegurado? (Sí/No): ")
    registro['tipo_sangre'] = input("Tipo de sangre: ")
    registro['direccion'] = input("Dirección: ")
    registro['telefono_residencial'] = input("Teléfono residencial: ")
    registro['telefono_celular'] = input("Teléfono celular: ")

    while True:
        fecha_str = input("Fecha de nacimiento (YYYY-MM-DD): ")
        edad = calcular_edad(fecha_str)
        if edad is not None:
            registro['fecha_nacimiento'] = fecha_str
            registro['edad'] = str(edad)
            break
        else:
            print("Formato incorrecto. Intente nuevamente.")

    datos.append(registro)

    with open(ARCHIVO_CSV, 'w', newline='', encoding='utf-8') as archivo:
        writer = csv.DictWriter(archivo, fieldnames=CAMPOS)
        writer.writeheader()
        writer.writerows(datos)

    print(f"Registro con ID {nuevo_id} guardado con éxito.\n")


def leer_registro():
    datos = obtener_datos()
    if not datos:
        print("No hay registros guardados.")
        return
    print(tabulate(datos, headers="keys", tablefmt="fancy_grid"))


def actualizar_registros():
    datos = obtener_datos()
    if not datos:
        print("No hay registros para actualizar.")
        return
    
    id_buscar = input("Digite el ID que desea actualizar: ")

    for persona in datos:
        if persona["id"] == id_buscar:
            print("\nRegistro encontrado:")
            print(tabulate([persona], headers="keys", tablefmt="fancy_grid"))

            print("\n--- Actualice los campos (deje vacío para no modificar) ---")

            for campo in CAMPOS:
                if campo == "id":
                    continue

                nuevo_valor = input(f"{campo} ({persona[campo]}): ")

                if nuevo_valor.strip() != "":
                    persona[campo] = nuevo_valor

                    if campo == "fecha_nacimiento":
                        edad_nueva = calcular_edad(nuevo_valor)
                        persona["edad"] = str(edad_nueva) if edad_nueva else persona["edad"]
            
            with open(ARCHIVO_CSV, "w", newline="", encoding="utf-8") as archivo:
                writer = csv.DictWriter(archivo, fieldnames=CAMPOS)
                writer.writeheader()
                writer.writerows(datos)

            print("\nRegistro actualizado con éxito.")
            return

    print("No se encontró un registro con ese ID.")


def eliminar_registros():
    datos = obtener_datos()
    if not datos:
        print("No hay registros para eliminar.")
        return

    id_eliminar = input("Digite el ID a eliminar: ")

    for persona in datos:
        if persona["id"] == id_eliminar:
            print("\nRegistro encontrado:")
            print(tabulate([persona], headers="keys", tablefmt="fancy_grid"))

            confirmar = input("¿Seguro que desea eliminarlo? (s/n): ")
            if confirmar.lower() == "s":
                datos.remove(persona)

                with open(ARCHIVO_CSV, "w", newline="", encoding="utf-8") as archivo:
                    writer = csv.DictWriter(archivo, fieldnames=CAMPOS)
                    writer.writeheader()
                    writer.writerows(datos)

                print("Registro eliminado con éxito.")
            else:
                print("Eliminación cancelada.")
            return

    print("No existe un registro con ese ID.")


def buscar_registro_id():
    datos = obtener_datos()
    if not datos:
        print("No hay registros.")
        return
    
    buscar = input("Ingrese el ID a buscar: ")

    for persona in datos:
        if persona["id"] == buscar:
            print("\nRegistro encontrado:")
            print(tabulate([persona], headers="keys", tablefmt="fancy_grid"))
            return
    
    print("No existe un registro con ese ID.")


#----------------------------------------------------------
# MENÚ PRINCIPAL
#----------------------------------------------------------

def menu_principal():
    inicializar_csv()
    print("\n>>> Bienvenido al sistema de registro <<<\n")

    while True:
        print("1. Crear registro")
        print("2. Ver registros")
        print("3. Actualizar registro")
        print("4. Buscar registro por ID")
        print("5. Eliminar registro")
        print("6. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            crear_registros()
        elif opcion == "2":
            leer_registro()
        elif opcion == "3":
            actualizar_registros()
        elif opcion == "4":
            buscar_registro_id()
        elif opcion == "5":
            eliminar_registros()
        elif opcion == "6":
            print("Saliendo del programa...")
            break
        else:
            print("Opción inválida. Intente otra vez.\n")


if __name__ == "__main__":
    menu_principal()