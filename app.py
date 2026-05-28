import os

CARPETA_CLIENTES = "clientes"

if not os.path.exists(CARPETA_CLIENTES):
    os.makedirs(CARPETA_CLIENTES)

clientes_hash = {}


def cargar_clientes():
    archivos = os.listdir(CARPETA_CLIENTES)
    for archivo in archivos:
        if archivo.endswith(".txt"):
            nombre = archivo.replace(".txt", "").replace("_", " ")
            clientes_hash[nombre.lower()] = archivo


def crear_archivo_nombre(nombre):
    return nombre.lower().replace(" ", "_") + ".txt"


def crear_cliente():
    print("\n--- Crear nuevo cliente ---")
    nombre = input("Nombre del cliente: ").strip()
    telefono = input("Teléfono: ").strip()
    correo = input("Correo: ").strip()
    servicio = input("Descripción del servicio solicitado: ").strip()

    clave = nombre.lower()

    if clave in clientes_hash:
        print("Este cliente ya existe. Usa la opción de actualizar cliente.")
        return

    archivo = crear_archivo_nombre(nombre)
    ruta = os.path.join(CARPETA_CLIENTES, archivo)

    with open(ruta, "w", encoding="utf-8") as file:
        file.write(f"Nombre: {nombre}\n")
        file.write(f"Teléfono: {telefono}\n")
        file.write(f"Correo: {correo}\n")
        file.write("Servicios solicitados:\n")
        file.write(f"- {servicio}\n")

    clientes_hash[clave] = archivo
    print("Cliente creado correctamente.")


def consultar_cliente():
    print("\n--- Consultar cliente ---")
    nombre = input("Nombre del cliente: ").strip().lower()

    if nombre not in clientes_hash:
        print("Cliente no encontrado.")
        return

    ruta = os.path.join(CARPETA_CLIENTES, clientes_hash[nombre])

    with open(ruta, "r", encoding="utf-8") as file:
        print("\nInformación del cliente:")
        print(file.read())


def actualizar_cliente():
    print("\n--- Actualizar cliente recurrente ---")
    nombre = input("Nombre del cliente: ").strip().lower()

    if nombre not in clientes_hash:
        print("Cliente no encontrado.")
        return

    nuevo_servicio = input("Nueva descripción del servicio solicitado: ").strip()
    ruta = os.path.join(CARPETA_CLIENTES, clientes_hash[nombre])

    with open(ruta, "a", encoding="utf-8") as file:
        file.write(f"- {nuevo_servicio}\n")

    print("Cliente actualizado correctamente.")


def modificar_cliente():
    print("\n--- Modificar información del cliente ---")
    nombre = input("Nombre del cliente: ").strip().lower()

    if nombre not in clientes_hash:
        print("Cliente no encontrado.")
        return

    nuevo_nombre = input("Nuevo nombre: ").strip()
    telefono = input("Nuevo teléfono: ").strip()
    correo = input("Nuevo correo: ").strip()
    servicio = input("Descripción del servicio: ").strip()

    archivo_actual = clientes_hash[nombre]
    ruta_actual = os.path.join(CARPETA_CLIENTES, archivo_actual)

    nuevo_archivo = crear_archivo_nombre(nuevo_nombre)
    nueva_ruta = os.path.join(CARPETA_CLIENTES, nuevo_archivo)

    with open(nueva_ruta, "w", encoding="utf-8") as file:
        file.write(f"Nombre: {nuevo_nombre}\n")
        file.write(f"Teléfono: {telefono}\n")
        file.write(f"Correo: {correo}\n")
        file.write("Servicios solicitados:\n")
        file.write(f"- {servicio}\n")

    if ruta_actual != nueva_ruta and os.path.exists(ruta_actual):
        os.remove(ruta_actual)

    del clientes_hash[nombre]
    clientes_hash[nuevo_nombre.lower()] = nuevo_archivo

    print("Información del cliente modificada correctamente.")


def eliminar_cliente():
    print("\n--- Eliminar cliente ---")
    nombre = input("Nombre del cliente: ").strip().lower()

    if nombre not in clientes_hash:
        print("Cliente no encontrado.")
        return

    ruta = os.path.join(CARPETA_CLIENTES, clientes_hash[nombre])
    os.remove(ruta)
    del clientes_hash[nombre]

    print("Cliente eliminado correctamente.")


def listar_clientes():
    print("\n--- Lista de clientes ---")

    if not clientes_hash:
        print("No hay clientes registrados.")
        return

    for cliente in clientes_hash:
        print(f"- {cliente.title()}")


def menu():
    cargar_clientes()

    while True:
        print("\n===== SISTEMA AXANET =====")
        print("1. Crear nuevo cliente")
        print("2. Consultar cliente")
        print("3. Actualizar cliente recurrente")
        print("4. Modificar información del cliente")
        print("5. Eliminar cliente")
        print("6. Listar clientes")
        print("7. Salir")

        opcion = input("Selecciona una opción: ")

        if opcion == "1":
            crear_cliente()
        elif opcion == "2":
            consultar_cliente()
        elif opcion == "3":
            actualizar_cliente()
        elif opcion == "4":
            modificar_cliente()
        elif opcion == "5":
            eliminar_cliente()
        elif opcion == "6":
            listar_clientes()
        elif opcion == "7":
            print("Saliendo del sistema Axanet...")
            break
        else:
            print("Opción no válida. Intenta de nuevo.")


menu()