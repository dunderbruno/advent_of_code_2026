import unittest
from dia_dois import calcular_distancia
from dia_dois_parte_dois import rearrange_program, calcular_maior_distancia

class TestCalcularDistancia(unittest.TestCase):
    def test_calcular_distancia(self):
        test_cases = [
            ('roygbv', 11),
            ('vbgyor', 30),
            ('vvvvvv', 35),
        ]
        
        for program, expected_distance in test_cases:
            with self.subTest(program=program):
                self.assertEqual(calcular_distancia(program), expected_distance)

    def test_rearrange_program(self):
        test_cases = [
            ('rybryb', 'rrbbyy'),
            ('vrvbvg', 'rvvvbg'),
            ('groovyyoyo', 'rvgyyyoooo'),
            ('roygbvroygbvroygbv', 'rrrvvvbbbgggyyyooo'),
        ]
        
        for program, expected_rearranged in test_cases:
            with self.subTest(program=program):
                rearranged = rearrange_program(program)
                self.assertEqual(rearranged, expected_rearranged)

    def test_calcular_maior_distancia(self):
        test_cases = [
            ('rybryb', 32),
            ('vrvbvg', 33),
            ('groovyyoyo', 55),
            ('roygbvroygbvroygbv', 103),
        ]

        for program, expected_max_distance in test_cases:
            with self.subTest(program=program):
                self.assertEqual(calcular_maior_distancia(program), expected_max_distance)