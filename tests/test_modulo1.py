""" Pruebas para esPalindromo. Autor: Hugo Vico Santiago """

import unittest
from app.modulo1.funciones import esPalindromo

class TestEsPalindromo(unittest.TestCase):
    # Casos válidos comunes
    def test_palindromo_simple_minusculas(self):
        self.assertTrue(esPalindromo("ana"))

    def test_palindromo_simple_mayusculas(self):
        self.assertTrue(esPalindromo("Ana"))

    def test_no_palindromo_simple(self):
        self.assertFalse(esPalindromo("python"))

    # Con espacios y signos de puntuación
    def test_palindromo_con_espacios_y_puntuacion(self):
        self.assertTrue(esPalindromo("Anita lava la tina"))
        self.assertTrue(esPalindromo("¿Acaso hubo búhos acá?"))
        self.assertTrue(esPalindromo("A man, a plan, a canal: Panama!"))

    # Con tildes y diéresis
    def test_palindromo_con_tildes_dieresis(self):
        self.assertTrue(esPalindromo("Reconócér"))
        self.assertTrue(esPalindromo("Sé verlas al revés"))
        self.assertTrue(esPalindromo("Séres seres"))


    # Dígitos y mezclas
    def test_palindromo_con_digitos(self):
        self.assertTrue(esPalindromo("12321"))
        self.assertFalse(esPalindromo("123421"))
        self.assertTrue(esPalindromo("x1a2a1x"))

    # Cadena vacía y sólo símbolos > False
    def test_cadena_vacia(self):
        self.assertFalse(esPalindromo(""))

    def test_solo_simbolos(self):
        self.assertFalse(esPalindromo("!!!...,,,   "))

    # Entradas no válidas
    def test_entrada_no_str_int(self):
        with self.assertRaises(TypeError):
            esPalindromo(123)

    def test_entrada_no_str_none(self):
        with self.assertRaises(TypeError):
            esPalindromo(None)

    # Parametrización con subtests
    def test_parametrizado_varios_palindromos(self):
        casos_true = [
            "Radar", "Neuquen", "La ruta natural",
            "No 'x' in Nixon", "Adan no calla con nada"
        ]
        for s in casos_true:
            with self.subTest(caso=s):
                self.assertTrue(esPalindromo(s))

    def test_parametrizado_varios_no_palindromos(self):
        casos_false = [
            "Desarrollo seguro", "Hola mundo", "ananas",
            "Test 123421", "palíndromo?"
        ]
        for s in casos_false:
            with self.subTest(caso=s):
                self.assertFalse(esPalindromo(s))

if __name__ == "__main__":
    unittest.main(verbosity=2)