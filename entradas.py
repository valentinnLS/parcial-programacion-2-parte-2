from funciones import verificar_es_entero

def ingresar_cadena(mensaje: str, mensaje_error: str = "ERROR, la cadena no puede estar vacía", cantidad_minima: int = 1):
    """Pide un texto y repite el pedido mientras sea demasiado corto.

    Args:
        mensaje (str): texto que se muestra al pedir el dato.
        mensaje_error (str): texto que se muestra si el ingreso es inválido.
        cantidad_minima (int): cantidad mínima de caracteres requerida.

    Returns:
        str: texto ingresado por el usuario.
    """
    cadena = input(mensaje)

    while len(cadena) < cantidad_minima:
        print(mensaje_error)
        cadena = input(mensaje)

    return cadena

def ingresar_entero_positivo(mensaje:str = "Ingrese un numero: ",mensaje_error_1:str = "ERROR,el numero no puede estar vacio", mensaje_error_2:str = "el numero es negativo o esta en un formato invalido") -> int:
    """Pide un entero no negativo hasta que el ingreso sea válido.

    Args:
        mensaje (str): texto que se muestra al pedir el dato.
        mensaje_error_1 (str): error si el ingreso está vacío.
        mensaje_error_2 (str): error si es negativo o tiene formato inválido.

    Returns:
        int: número entero no negativo ingresado por el usuario.
    """
    numero_str = ingresar_cadena(mensaje, mensaje_error_1)

    while not verificar_es_entero(numero_str):
        print(mensaje_error_2)
        numero_str = ingresar_cadena(mensaje, mensaje_error_1)

    return int(numero_str)


def ingresar_entero_rango(minimo:int,maximo:int,mensaje:str = "Ingrese un numero: ",mensaje_error_1:str = "ERROR, el numero no puede estar vacio",mensaje_error_2:str = "ERROR, el numero es negativo o esta en un formato invalido",mensaje_error_3:str = "ERROR, el numero esta fuera de rango") -> int:
    """Pide un entero dentro de un rango hasta que el ingreso sea válido.

    Reutiliza ingresar_entero_positivo para validar el formato.

    Args:
        minimo: Valor mínimo permitido (incluido).
        maximo: Valor máximo permitido (incluido).
        mensaje: Texto que se muestra al pedir el dato.
        mensaje_error_1: Error si el ingreso está vacío.
        mensaje_error_2: Error si el formato no es un entero válido.
        mensaje_error_3: Error si el número está fuera del rango.

    Returns:
        Número entero ingresado por el usuario, entre minimo y maximo.
    """
    numero = ingresar_entero_positivo(mensaje, mensaje_error_1, mensaje_error_2)

    while numero < minimo or numero > maximo:
        print(mensaje_error_3)
        numero = ingresar_entero_positivo(mensaje, mensaje_error_1, mensaje_error_2)

    return numero

def pedir_plan() -> int:
    """Pide un plan de estudios hasta que sea 1991, 2003 o 2024.

    Returns:
        int: plan elegido por el usuario.
    """
    mensaje = "Ingrese el plan (1991, 2003 o 2024): "
    plan = ingresar_entero_positivo(mensaje)
    while plan != 1991 and plan != 2003 and plan != 2024:
        print("Error: el plan debe ser 1991, 2003 o 2024.")
        plan = ingresar_entero_positivo(mensaje)
    return plan

