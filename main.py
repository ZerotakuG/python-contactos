import json
import os

ARCHIVO = "contactos.json"

def cargar():
    if os.path.exists(ARCHIVO):
        with open(ARCHIVO, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def guardar(contactos):
    with open(ARCHIVO, "w", encoding="utf-8") as f:
        json.dump(contactos, f, ensure_ascii=False, indent=2)

def listar(contactos):
    if not contactos:
        print("\nNo hay contactos registrados.")
        return
    print("\n--- Contactos ---")
    for i, c in enumerate(contactos, 1):
        print(f"{i}. {c['nombre']:<20} | Tel: {c['telefono']:<15} | Email: {c['email']}")

def agregar(contactos):
    nombre   = input("Nombre   : ").strip()
    telefono = input("Teléfono : ").strip()
    email    = input("Email    : ").strip()
    contactos.append({"nombre": nombre, "telefono": telefono, "email": email})
    guardar(contactos)
    print(f"✓ '{nombre}' agregado.")

def editar(contactos):
    listar(contactos)
    if not contactos:
        return
    try:
        idx = int(input("Número a editar: ")) - 1
        if not (0 <= idx < len(contactos)):
            print("Número inválido.")
            return
        c = contactos[idx]
        nuevo_nombre   = input(f"Nombre   [{c['nombre']}]: ").strip()
        nuevo_telefono = input(f"Teléfono [{c['telefono']}]: ").strip()
        nuevo_email    = input(f"Email    [{c['email']}]: ").strip()
        if nuevo_nombre:   c["nombre"]   = nuevo_nombre
        if nuevo_telefono: c["telefono"] = nuevo_telefono
        if nuevo_email:    c["email"]    = nuevo_email
        guardar(contactos)
        print("✓ Contacto actualizado.")
    except ValueError:
        print("Entrada inválida.")

def eliminar(contactos):
    listar(contactos)
    if not contactos:
        return
    try:
        idx = int(input("Número a eliminar: ")) - 1
        if not (0 <= idx < len(contactos)):
            print("Número inválido.")
            return
        nombre = contactos.pop(idx)["nombre"]
        guardar(contactos)
        print(f"✓ '{nombre}' eliminado.")
    except ValueError:
        print("Entrada inválida.")

def main():
    contactos = cargar()
    acciones = {
        "1": lambda: listar(contactos),
        "2": lambda: agregar(contactos),
        "3": lambda: editar(contactos),
        "4": lambda: eliminar(contactos),
    }
    while True:
        print("\n=== GESTOR DE CONTACTOS ===")
        print("1. Ver contactos")
        print("2. Agregar contacto")
        print("3. Editar contacto")
        print("4. Eliminar contacto")
        print("0. Salir")
        op = input("Opción: ").strip()
        if op == "0":
            print("¡Hasta luego!")
            break
        accion = acciones.get(op)
        if accion:
            accion()
        else:
            print("Opción no válida.")

if __name__ == "__main__":
    main()
