""" Definición de clases para el análisis de frases. Autor: Hugo Vico Santiago """

from app.modulo1.funciones import esPalindromo

class Frase:

    def __init__(self, texto: str):
        if not isinstance(texto, str):
            raise TypeError("La frase debe ser una cadena de texto.")
        self.texto = texto.strip()

    def es_palindroma(self) -> bool:
        """ True si la frase es palíndroma, False si no lo es. """
        return esPalindromo(self.texto)

    def mostrar_resultado(self) -> str:
        """ Devuelve un mensaje indicando si la frase es palíndroma. """

        if self.es_palindroma():
            return "La frase es palíndroma."
        else:
            return "La frase no es palíndroma."