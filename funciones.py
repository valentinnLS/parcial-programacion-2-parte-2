import time
import os

ASC = True
DESC = False

def limpiar_consola():
    """Limpia la pantalla de la consola (Windows).

    Returns:
        None: la función solo limpia la pantalla.
    """
    os.system("cls")

def refrescar_menu(mensaje_menu: str = "Toque Enter para continuar...",
                tiempo_menu: int = 0):
    """Pausa el programa y limpia la consola.

    Si tiempo_menu es 0 espera a que el usuario toque Enter; si es
    mayor que 0 espera esa cantidad de segundos.

    Args:
        mensaje_menu (str): texto que se muestra al esperar Enter.
        tiempo_menu (int): segundos de espera (0 para esperar Enter).

    Returns:
        None: la función solo interactúa con el usuario.
    """
    if tiempo_menu == 0:
        input(mensaje_menu)
    else:
        time.sleep(tiempo_menu)
    limpiar_consola()

def verificar_array(array:list) -> bool:
    """Verifica que lo recibido sea una lista con al menos un elemento.

    Args:
        array (list): lista a verificar.

    Returns:
        bool: True si es una lista no vacía, False en caso contrario.
    """
    return type(array) == list and len(array) > 0


def verificar_cadena(cadena:str) -> bool:
    """Verifica que lo recibido sea una cadena con al menos un carácter.

    Args:
        cadena (str): cadena a verificar.

    Returns:
        bool: True si es una cadena no vacía, False en caso contrario.
    """
    
    return type(cadena) == str and len(cadena) > 0

def separar_cadena(cadena:str,separador:str) -> list:
    lista_separada = []
    cadena_nueva = ""
    if type(cadena) == str and (type(separador) == str and len(separador) == 1):
        for i in range(len(cadena)):
            if cadena[i] == separador:
                lista_separada.append(cadena_nueva)
                cadena_nueva = ""
            else:
                cadena_nueva += cadena[i]
        lista_separada.append(cadena_nueva)
    
    return lista_separada

def unir_cadena(lista:list,separador:str) -> str:
    cadena_nueva = ""
    
    for i in range(len(lista)):
        if i == len(lista) - 1:
            cadena_nueva += f"{str(lista[i])}"
        else:
            cadena_nueva += f"{str(lista[i])}{separador}"
        
    return cadena_nueva

def verificar_es_entero(cadena:str) -> bool:
    """Verifica que una cadena represente un número entero no negativo.

    Recorre la cadena y comprueba con verificar_numero que cada
    carácter sea un dígito.

    Args:
        cadena (str): cadena a verificar.

    Returns:
        bool: True si todos los caracteres son dígitos, False si la cadena
        está vacía, no es una cadena o tiene algún carácter que no es dígito.
    """
    if verificar_cadena(cadena):
        for i in range(len(cadena)):
            caracter_ascii = ord(cadena[i])
            if not verificar_numero(caracter_ascii):
                return False
        return True
    else:
        return False

def verificar_numero(caracter_ascii: int) -> bool:
    """Verifica si un código ASCII corresponde a un dígito (del "0" al "9").

    Args:
        caracter_ascii (int): código ASCII del carácter (obtenido con ord).

    Returns:
        bool: True si está entre 48 y 57 (dígitos), False en caso contrario.
    """
    
    return caracter_ascii >= 48 and caracter_ascii <= 57

def crear_diccionario_alumno(linea:str):
    lista_datos = separar_cadena(linea,",")
    diccionario_alumno = {}
    diccionario_alumno["nombre"] = lista_datos[0]
    diccionario_alumno["apellido"] = lista_datos[1]
    diccionario_alumno["dni"] = int(lista_datos[2])
    diccionario_alumno["edad"] = int(lista_datos[3])
    diccionario_alumno["domicilio"] = lista_datos[4]
    diccionario_alumno["nota_final"] = float(lista_datos[5])

    return diccionario_alumno

def buscar_por_plan(alumnos: list, plan: int) -> list:
    """Busca los alumnos que se recibieron en un plan.

    Args:
        alumnos (list): lista de diccionarios de alumnos.
        plan (int): plan de estudios buscado.

    Returns:
        list: alumnos del plan indicado.
    """
    resultado = []
    for i in range(len(alumnos)):
        if alumnos[i]["plan"] == plan:
            resultado.append(alumnos[i])
    return resultado

def calcular_promedio(suma: int, cantidad: int) -> float:
    """Calcula un promedio evitando la división por cero.

    Args:
        suma (int): suma de los valores.
        cantidad (int): cantidad de valores.

    Returns:
        float: promedio, o 0 si la cantidad es 0.
    """
    promedio = 0
    if cantidad > 0:
        promedio = suma / cantidad
    return promedio

def sumar_notas(alumnos: list) -> float:
    """Suma la nota promedio de todos los alumnos de la lista.

    Args:
        alumnos (list): lista de diccionarios de alumnos.

    Returns:
        float: suma de las notas promedio.
    """
    acumulador = 0
    for i in range(len(alumnos)):
        acumulador += alumnos[i]["nota_promedio"]
    return acumulador

def calcular_promedio_notas(alumnos: list) -> float:
    """Calcula la nota promedio general de una lista de alumnos.

    Args:
        alumnos (list): lista de diccionarios de alumnos.

    Returns:
        float: promedio de las notas, o 0 si la lista está vacía.
    """
    return calcular_promedio(sumar_notas(alumnos), len(alumnos))

def buscar_egreso_anterior(alumnos: list, año: int) -> list:
    """Busca los alumnos que egresaron antes de un año.

    Args:
        alumnos (list): lista de diccionarios de alumnos.
        anio (int): año límite (exclusivo).

    Returns:
        list: alumnos que egresaron antes del año indicado.
    """
    resultado = []
    for i in range(len(alumnos)):
        if alumnos[i]["egreso"] < año:
            resultado.append(alumnos[i])
    return resultado

def buscar_nota_mayor(alumnos: list, nota: float) -> list:
    """Busca los alumnos con nota promedio mayor a un valor.

    Args:
        alumnos (list): lista de diccionarios de alumnos.
        nota (float): nota límite (exclusiva).

    Returns:
        list: alumnos con nota promedio mayor al valor indicado.
    """
    resultado = []
    for i in range(len(alumnos)):
        if alumnos[i]["nota_promedio"] > nota:
            resultado.append(alumnos[i])
    return resultado

def intercambiar_array(lista:list,izq:int,der:int) -> None:
    aux_izq = lista[izq]
    lista[izq] = lista[der]
    lista[der] = aux_izq

def ordenar_array_diccionarios(lista_diccionarios:list,clave:str,criterio:bool = ASC) -> list:
    """Devuelve una copia de la lista de diccionarios ordenada por una clave.

    No modifica la lista original: ordena una copia (selección con intercambios).

    Args:
        lista_diccionarios (list): lista de diccionarios a ordenar.
        clave (str): clave del diccionario por la que se ordena (ej: "apellido").
        criterio (bool): ASC para [A-Z] o DESC para [Z-A].

    Returns:
        list: nueva lista ordenada, o lista vacía si la lista recibida no es válida.
    """
    #ASC --> [A-Z]
    #DESC --> [Z-A]
    copia = []
    if verificar_array(lista_diccionarios):
        copia = lista_diccionarios.copy()
        for izq in range(len(copia) - 1):
            for der in range(izq + 1,len(copia)):
                if criterio == ASC and copia[izq][clave] > copia[der][clave]:
                    intercambiar_array(copia,izq,der)
                elif criterio == DESC and copia[izq][clave] < copia[der][clave]:
                    intercambiar_array(copia,izq,der)
    return copia




