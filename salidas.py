from funciones import verificar_array
"""Funciones para la salida de datos."""

def mostrar_menu():
    """Muestra las opciones del menú principal.

    Returns:
        None: la función solo imprime por pantalla.
    """
    print("\n----- EGRESADOS TUP - UTN FRA -----")
    print("1) Cargar alumnos")
    print("2) Mostrar egresados por plan")
    print("3) Mostrar egresados anteriores al año 2000")
    print("4) Salón de la fama (nota mayor a 9)")
    print("5) Mostrar alumnos por apellido")
    print("0) Salir")

def mostrar_diccionario_alumno(alumno: dict, mensaje_error: str = "ERROR. El alumno no se puede mostrar") -> None:
    
    if type(alumno) == dict:
        print(f"LEGAJO : {alumno.get('legajo', 'NO ENCONTRADO')}")
        print(f"NOMBRE COMPLETO : {alumno.get('nombre', 'NO ENCONTRADO')} {alumno.get('apellido', 'NO ENCONTRADO')}")
        print(f"EGRESO : {alumno.get('egreso', 'NO ENCONTRADO')}")
        print(f"PLAN : {alumno.get('plan', 'NO ENCONTRADO')}")
        print(f"NOTA PROMEDIO : {alumno.get('nota_promedio', 'NO ENCONTRADO')}")
    else:
        print(mensaje_error)








