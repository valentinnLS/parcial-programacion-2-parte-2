"""Menú de opciones para el programa."""
import os
import time
from entradas import ingresar_entero_positivo,pedir_plan
from salidas import mostrar_menu,mostrar_diccionario_alumno
from funciones import refrescar_menu,limpiar_consola,buscar_por_plan,calcular_promedio_notas,buscar_egreso_anterior,buscar_nota_mayor,ordenar_array_diccionarios
from archivos import leer_json

RUTA_ARCHIVO = "alumnos.json"




def ejecutar_menu():
    
    
    alumnos = []
    datos_cargados = False
    
    

    while True:
        mostrar_menu()
        opcion = ingresar_entero_positivo("seleccione una opcion: ")
        if opcion == 0:
            print("Programa finalizado.")
            break
        elif opcion == 1:
            alumnos = leer_json(RUTA_ARCHIVO)
            datos_cargados = len(alumnos) > 0
            if datos_cargados:
                print(f"Se cargaron {len(alumnos)} alumnos.")
            else:
                print("Error: no se pudo cargar el archivo alumnos.json.")
        elif not datos_cargados:
            print("Primero debe cargar los alumnos (opción 1).")
        elif opcion == 2:
            opcion_mostrar_por_plan(alumnos)
        elif opcion == 3:
            opcion_mostrar_anteriores_2000(alumnos)
        elif opcion == 4:
            opcion_salon_fama(alumnos)
        elif opcion == 5:
            opcion_ordenar_apellidos(alumnos)
        else:
            print("Opción inválida.")
        refrescar_menu()

def opcion_mostrar_por_plan(alumnos: list):
    """Opción 2: muestra los egresados del plan elegido.

    Args:
        alumnos (list): lista de diccionarios de alumnos.

    Returns:
        None: la función solo interactúa con el usuario.
    """
    plan = pedir_plan()
    print("\n")
    resultado = buscar_por_plan(alumnos, plan)
    if len(resultado) == 0:
        print(f"Todavía no hay alumnos recibidos del plan {plan}.")
    else:
        for alumno in resultado:
            mostrar_diccionario_alumno(alumno)
            print("\n")

def opcion_mostrar_anteriores_2000(alumnos: list):
    """Opción 3: muestra los egresados anteriores al año 2000.

    Args:
        alumnos (list): lista de diccionarios de alumnos.

    Returns:
        None: la función solo interactúa con el usuario.
    """
    resultado = buscar_egreso_anterior(alumnos, 2000)
    print("\n")
    if len(resultado) == 0:
        print("No hay egresados anteriores al año 2000.")
    else:
        for alumno in resultado:
            mostrar_diccionario_alumno(alumno)
            print("\n")
        promedio = calcular_promedio_notas(resultado)
        print(f"Nota promedio general: {promedio:.2f}")

def opcion_salon_fama(alumnos: list):
    resultado = buscar_nota_mayor(alumnos, 9)
    if len(resultado) == 0:
        print("No hay alumnos con nota promedio mayor a 9.")
    else:
        for alumno in resultado:
            mostrar_diccionario_alumno(alumno)
            print("\n")
            promedio = calcular_promedio_notas(resultado)
        print(f"Nota promedio general: {promedio:.2f}") 

def opcion_ordenar_apellidos(alumnos: list):
    """Opción 5: muestra los alumnos ordenados por apellido (A-Z).

    Args:
        alumnos (list): lista de diccionarios de alumnos.

    Returns:
        None: la función solo interactúa con el usuario.
    """
    if len(alumnos) == 0:
        print("Error: no hay alumnos para mostrar.")
    else:
        ordenados = ordenar_array_diccionarios(alumnos,"apellido")
        for alumno in ordenados:
            mostrar_diccionario_alumno(alumno)
            print("\n")
