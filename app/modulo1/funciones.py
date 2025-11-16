""" Módulo: funciones de análisis de cadenas. Autor: Hugo Vico Santiago
Descripción: Función esPalindromo y utilidades asociadas. """

import unicodedata 
""" Librería estándar de Python que permite trabajar con caracteres Unicode. """
from typing import Any
""" Anotaciones de tipo en Python. """

def _strip_accents(text: str) -> str:
    """ Elimina acentos/diéresis de una cadena y descarta combinantes. No modifica mayúsculas, minúsculas ni otros símbolos. """
    
    # Pasa a forma NFD
    normalized = unicodedata.normalize("NFD", text)
    
    # Filtra marcas de acento combinante
    return "".join(ch for ch in normalized if unicodedata.category(ch) != "Mn")

def esPalindromo(cadena: Any) -> bool:
    """ Determina si el valor 'cadena' es palíndroma:
    - Ignora espacios y signos de puntuación.
    - No distingue de mayúsculas o minúsculas.
    - Elimina tildes y diéresis.
    - Maneja entrada no válida con TypeError.

    Devuelve: True si es palíndroma, False si no es palíndroma.
    Lanza: TypeError si 'cadena' no es str, por seguridad. """

    if not isinstance(cadena, str):
        raise TypeError("La entrada debe ser una cadena (str).")

    # Limpia: elimina acentos, pasa a minúsculas
    sin_acc = _strip_accents(cadena).lower()

    # Guarda sólo caracteres alfanuméricos
    limpio = "".join(ch for ch in sin_acc if ch.isalnum())

    # Si la cadena está vacía después de limpiar => no es palíndromo
    if not limpio:
        return False

    # Comparación con el reverso
    return limpio == limpio[::-1]