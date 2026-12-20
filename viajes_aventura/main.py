import getpass

from db import inicializar_bd
from seguridad import ErrorValidacion
from servicios import AuthService, DestinoService, PaqueteService, ReservaService

auth, destinos, paquetes, reservas = (
    AuthService(), DestinoService(), PaqueteService(), ReservaService())


def mostrar_destinos():
    lista = destinos.listar()
    if not lista:
        print("No hay destinos registrados.")
    for d in lista:
        print(f"[{d.id}] {d.nombre}, {d.pais} - ${d.costo:,.0f} | {d.descripcion}")


def mostrar_paquetes():
    lista = paquetes.listar()
    if not lista:
        print("No hay paquetes disponibles.")
    for p in lista:
        nombres = ", ".join(d.nombre for d in p.destinos)
        print(f"[{p.id}] {p.nombre} ({p.fecha_inicio} a {p.fecha_fin})")
        print(f"     Destinos: {nombres}")
        print(f"     Costo por persona: ${p.costo_por_persona:,.0f} | "
              f"Cupos disponibles: {p.disponibles}/{p.cupos}")


def menu_destinos():
    while True:
        print("\n-- Gestión de destinos --")
        print("1. Listar\n2. Crear\n3. Modificar\n4. Eliminar\n0. Volver")
        op = input("Opción: ").strip()
        try:
            if op == "1":
                mostrar_destinos()
            elif op == "2":
                destinos.crear(input("Nombre: "), input("País: "),
                               input("Descripción: "), input("Costo: "))
                print("Destino creado.")
            elif op == "3":
                mostrar_destinos()
                destinos.modificar(int(input("ID a modificar: ")), input("Nombre: "),
                                   input("País: "), input("Descripción: "), input("Costo: "))
                print("Destino actualizado.")
            elif op == "4":
                mostrar_destinos()
                destinos.eliminar(int(input("ID a eliminar: ")))
                print("Destino eliminado.")
            elif op == "0":
                return
            else:
                print("Opción inválida.")
        except ErrorValidacion as e:
            print(f"⚠ {e}")
        except ValueError:
            print("⚠ Ingresa un valor numérico válido.")

def menu_usuario(u):
    while True:
        print(f"\n--- Hola {u.nombre} ({u.rol}) ---")
        print("1. Ver paquetes\n2. Reservar paquete\n3. Mi historial de reservas")
        if u.puede_gestionar():
            print("4. Gestionar destinos\n5. Crear paquete")
        print("0. Cerrar sesión")
        op = input("Opción: ").strip()
        try:
            if op == "1":
                mostrar_paquetes()
            elif op == "2":
                mostrar_paquetes()
                rid = reservas.reservar(u.id, int(input("ID del paquete: ")),
                                        input("Cantidad de personas: "))
                print(f"Reserva #{rid} realizada con éxito.")
            elif op == "3":
                hist = reservas.historial(u.id)
                if not hist:
                    print("Aún no tienes reservas.")
                for r in hist:
                    print(f"#{r.id} | {r.paquete_nombre} | {r.personas} persona(s) | "
                          f"${r.total:,.0f} | {r.fecha_reserva}")
            elif op == "4" and u.puede_gestionar():
                menu_destinos()
            elif op == "5" and u.puede_gestionar():
                mostrar_destinos()
                ids = [int(x) for x in input("IDs de destinos (separados por coma): ").split(",")]
                pid = paquetes.crear(input("Nombre del paquete: "),
                                     input("Fecha inicio (DD-MM-AAAA): "),
                                     input("Fecha fin (DD-MM-AAAA): "),
                                     input("Cupos: "), ids)
                print(f"Paquete #{pid} creado.")
            elif op == "0":
                return
            else:
                print("Opción inválida.")
        except ErrorValidacion as e:
            print(f"⚠ {e}")
        except ValueError:
            print("⚠ Ingresa un valor numérico válido.")


def main():
    inicializar_bd()
    if not auth.existe_admin():
        print("Aviso: aún no existe un administrador. Créelo con: python crear_admin.py")
    intentos = 0
    while True:
        print("\n=== VIAJES AVENTURA ===\n1. Iniciar sesión\n2. Registrarse\n0. Salir")
        op = input("Opción: ").strip()
        try:
            if op == "1":
                u = auth.login(input("Correo: "), getpass.getpass("Contraseña: "))
                if u:
                    intentos = 0
                    menu_usuario(u)
                else:
                    intentos += 1
                    print("Credenciales inválidas.")
                    if intentos >= 3:
                        print("Demasiados intentos fallidos. Cerrando el sistema.")
                        break
            elif op == "2":
                auth.registrar(input("Nombre: "), input("Correo: "),
                               getpass.getpass("Contraseña: "))
                print("Registro exitoso. Ya puedes iniciar sesión.")
            elif op == "0":
                print("¡Hasta pronto!")
                break
            else:
                print("Opción inválida.")
        except ErrorValidacion as e:
            print(f"⚠ {e}")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nPrograma cerrado por el usuario. ¡Hasta pronto!")
