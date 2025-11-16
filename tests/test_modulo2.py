""" Pruebas para la clase Frase del módulo2. Autor: Hugo Vico Santiago """

import unittest
from app.modulo2.clases import Frase

class TestFrase(unittest.TestCase):

    def test_frase_palindroma_simple(self):
        frase = Frase("Ana")
        self.assertTrue(frase.es_palindroma())
        self.assertEqual(frase.mostrar_resultado(), "La frase es palíndroma.")

    def test_frase_palindroma_con_tildes(self):
        frase = Frase("Sé verlas al revés")
        self.assertTrue(frase.es_palindroma())
        self.assertEqual(frase.mostrar_resultado(), "La frase es palíndroma.")

    def test_frase_no_palindroma(self):
        frase = Frase("Hola mundo")
        self.assertFalse(frase.es_palindroma())
        self.assertEqual(frase.mostrar_resultado(), "La frase no es palíndroma.")

    def test_frase_con_digitos(self):
        frase = Frase("12321")
        self.assertTrue(frase.es_palindroma())

    def test_frase_vacia(self):
        frase = Frase("")
        self.assertFalse(frase.es_palindroma())

    def test_frase_solo_simbolos(self):
        frase = Frase("!!!...,,,")
        self.assertFalse(frase.es_palindroma())

    def test_entrada_no_str(self):
        with self.assertRaises(TypeError):
            Frase(12345)

if __name__ == "__main__":
    unittest.main(verbosity=2)