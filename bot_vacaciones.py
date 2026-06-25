# SISTEMA DE GESTIÓN DE VACACIONES
# Organización Empresarial - TUP UTN


# DATOS: EMPLEADOS

empleados = [
    {
        "legajo": "E001",
        "nombre": "Garcia, Maria",
        "sector": "Cocina",
        "dias_disponibles": 16
    },
    {
        "legajo": "E002",
        "nombre": "Lopez, Juan",
        "sector": "Salon",
        "dias_disponibles": 14
    },
    {
        "legajo": "E003",
        "nombre": "Fernandez, Ana",
        "sector": "Cocina",
        "dias_disponibles": 20
    }
]

# DATOS: CALENDARIO
# Las fechas se representan como (mes, dia) para poder
# comparar correctamente entre distintos meses.

calendario = [
    {
        "legajo": "E003",
        "sector": "Cocina",
        "inicio": (7, 10),
        "fin":    (7, 20)
    },
    {
        "legajo": "E002",
        "sector": "Salon",
        "inicio": (7, 5),
        "fin":    (7, 15)
    }
]

# DATOS: SOLICITUDES

solicitudes = []



# FUNCIONES

def buscar_empleado(legajo):
    """
    Busca un empleado por legajo.
    Devuelve el empleado si existe, None si no existe.
    """
    for empleado in empleados:
        if empleado["legajo"] == legajo:
            return empleado
    return None


def hay_conflicto(sector, inicio, fin, legajo_solicitante):
    """
    Verifica si existen vacaciones superpuestas dentro del mismo sector.
    - La superposición se evalúa SOLO entre empleados del mismo sector.
    - Se excluye el propio legajo para evitar conflicto consigo mismo.
    """
    for vacacion in calendario:
        if vacacion["sector"] == sector and vacacion["legajo"] != legajo_solicitante:
            if inicio <= vacacion["fin"] and fin >= vacacion["inicio"]:
                return True
    return False


def pedir_fecha(mensaje):
    """
    Solicita al usuario una fecha en formato MES y DIA por separado.
    Devuelve una tupla (mes, dia) o None si el input es inválido.
    """
    print(f"\n  {mensaje}")
    try:
        mes = int(input("    Mes (1-12): "))
        if mes < 1 or mes > 12:
            print("\nError: El mes debe estar entre 1 y 12.")
            return None
        dias_por_mes = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
        max_dia = dias_por_mes[mes]

        dia = int(input(f"    Día (1-{max_dia}): "))
        if dia < 1 or dia > max_dia:
            print(f"\nError: El mes {mes} tiene como máximo {max_dia} días.")
            return None

        return (mes, dia)

    except ValueError:
        print("\nError: Debe ingresar números enteros.")
        return None


def fecha_str(tupla):
    """Convierte (mes, dia) a string legible."""
    return f"{tupla[1]:02d}/{tupla[0]:02d}"


def mostrar_solicitudes():
    """
    Muestra todas las solicitudes registradas en la sesión.
    """
    if not solicitudes:
        print("\nNo hay solicitudes registradas en esta sesión.")
        return

    print("\n==========================")
    print(" SOLICITUDES REGISTRADAS")
    print("==========================")
    for i, sol in enumerate(solicitudes, 1):
        print(f"\n  Solicitud #{i}")
        print(f"  Legajo  : {sol['legajo']}")
        print(f"  Días    : {sol['dias']}")
        print(f"  Inicio  : {fecha_str(sol['inicio'])}")
        print(f"  Fin     : {fecha_str(sol['fin'])}")
        print(f"  Estado  : {sol['estado']}")


# MENÚ PRINCIPAL
# Estados del proceso:
# ESTADO 1 - INICIO       : muestra menú, espera opción
# ESTADO 2 - CONSULTA     : busca empleado y muestra saldo
# ESTADO 3 - SOLICITUD    : verifica saldo (Gateway 1)
# ESTADO 4 - FECHAS       : verifica conflicto (Gateway 2)
# ESTADO 5 - CONFIRMACION : registra o cancela
# ESTADO 6 - FIN          : salida del sistema

while True:

    # ESTADO 1: INICIO
    print("\n==========================")
    print(" SISTEMA DE VACACIONES")
    print("==========================")
    print("1. Consultar saldo")
    print("2. Solicitar vacaciones")
    print("3. Ver solicitudes")
    print("4. Salir")

    opcion = input("Seleccione una opción: ").strip()

    # OPCIÓN 1: CONSULTAR SALDO

    if opcion == "1":

        # ESTADO 2: CONSULTA
        legajo = input("Ingrese su legajo: ").strip().upper()

        if not legajo:
            print("\nError: Debe ingresar un legajo.")
            continue

        empleado = buscar_empleado(legajo)

        if empleado:
            print("\nEmpleado encontrado")
            print("Nombre          :", empleado["nombre"])
            print("Sector          :", empleado["sector"])
            print("Días disponibles:", empleado["dias_disponibles"])
        else:
            print("\nError: Legajo inexistente.")

    # OPCIÓN 2: SOLICITAR VACACIONES

    elif opcion == "2":

        # ESTADO 2: BUSCAR EMPLEADO
        legajo = input("Ingrese su legajo: ").strip().upper()

        if not legajo:
            print("\nError: Debe ingresar un legajo.")
            continue

        empleado = buscar_empleado(legajo)

        if not empleado:
            print("\nError: Legajo inexistente.")
            continue

        print("\nEmpleado        :", empleado["nombre"])
        print("Sector          :", empleado["sector"])
        print("Días disponibles:", empleado["dias_disponibles"])

        try:

            dias_solicitados = int(
                input("\n¿Cuántos días desea solicitar?: ")
            )

            # Camino infeliz: días negativos o cero
            if dias_solicitados <= 0:
                print("\nError: Debe solicitar al menos 1 día.")
                continue

            # ESTADO 3 - GATEWAY 1: ¿Tiene saldo suficiente?

            if dias_solicitados > empleado["dias_disponibles"]:
                print("\nNo posee días suficientes para esa solicitud.")
                print(f"Días disponibles: {empleado['dias_disponibles']}")
                continue

            # ESTADO 4: INGRESO DE FECHAS
            print("\nIngrese la fecha de INICIO de sus vacaciones:")
            inicio = pedir_fecha("Fecha de inicio:")
            if not inicio:
                continue

            print("\nIngrese la fecha de FIN de sus vacaciones:")
            fin = pedir_fecha("Fecha de fin:")
            if not fin:
                continue

            # Camino infeliz: fin antes o igual que inicio
            if fin <= inicio:
                print("\nError: La fecha de fin debe ser posterior a la fecha de inicio.")
                continue

            # GATEWAY 2: ¿Existe conflicto de sector?
            # Se pasa el legajo para no detectar conflicto consigo mismo

            conflicto = hay_conflicto(
                empleado["sector"], inicio, fin, legajo
            )

            if conflicto:
                print(f"\nConflicto detectado.")
                print(f"Ya hay un empleado de {empleado['sector']} con vacaciones en esas fechas.")
                print("Debe seleccionar nuevas fechas.")
                continue

            # ESTADO 5: CONFIRMACIÓN

            print("\nSolicitud válida. Revisá los datos:")
            print(f"  Empleado : {empleado['nombre']}")
            print(f"  Sector   : {empleado['sector']}")
            print(f"  Días     : {dias_solicitados}")
            print(f"  Inicio   : {fecha_str(inicio)}")
            print(f"  Fin      : {fecha_str(fin)}")

            confirmacion = input(
                "\n¿Desea confirmar la solicitud? (S/N): "
            ).strip().upper()

            # Camino infeliz: respuesta inválida
            if confirmacion not in ["S", "N"]:
                print("\nRespuesta no reconocida. Solicitud cancelada.")
                continue

            if confirmacion == "S":

                empleado["dias_disponibles"] -= dias_solicitados

                solicitud = {
                    "legajo": empleado["legajo"],
                    "dias": dias_solicitados,
                    "inicio": inicio,
                    "fin": fin,
                    "estado": "Pendiente de aprobación"
                }
                solicitudes.append(solicitud)

                calendario.append({
                    "legajo": empleado["legajo"],
                    "sector": empleado["sector"],
                    "inicio": inicio,
                    "fin": fin
                })

                print("\nSolicitud confirmada y registrada.")
                print("El encargado de personal fue notificado.")
                print("Días restantes:", empleado["dias_disponibles"])

            else:
                print("\nSolicitud cancelada.")

        except ValueError:
            print("\nError: Debe ingresar números enteros.")

    # OPCIÓN 3: VER SOLICITUDES

    elif opcion == "3":
        mostrar_solicitudes()

    # OPCIÓN 4: SALIR

    elif opcion == "4":

        # ESTADO 6: FIN
        print("\nHasta luego.")
        break

    else:
        print("\nOpción inválida. Ingrese 1, 2, 3 o 4.")
