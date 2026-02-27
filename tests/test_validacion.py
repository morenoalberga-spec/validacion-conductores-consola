import unittest

from main import evaluar_conductor, interpretar_si_no


class ValidacionConductorTests(unittest.TestCase):
    def test_apto_cuando_cumple_todo(self) -> None:
        resultado = evaluar_conductor(True, True, 7)
        self.assertTrue(resultado.apto)
        self.assertEqual(resultado.razones, [])

    def test_no_apto_por_licencia(self) -> None:
        resultado = evaluar_conductor(False, True, 8)
        self.assertFalse(resultado.apto)
        self.assertIn("Licencia no vigente", resultado.razones)

    def test_no_apto_por_alcohol(self) -> None:
        resultado = evaluar_conductor(True, False, 8)
        self.assertFalse(resultado.apto)
        self.assertIn("Prueba de alcohol positiva", resultado.razones)

    def test_no_apto_por_sueno(self) -> None:
        resultado = evaluar_conductor(True, True, 4)
        self.assertFalse(resultado.apto)
        self.assertTrue(any("Horas de sueño insuficientes" in r for r in resultado.razones))


class InterpretacionSiNoTests(unittest.TestCase):
    def test_reconoce_variantes_afirmativas(self) -> None:
        for texto in ["si", "sí", "S", "yes", "claro", "sii"]:
            self.assertTrue(interpretar_si_no(texto))

    def test_reconoce_variantes_negativas(self) -> None:
        for texto in ["no", "N", "false", "falso", "nop"]:
            self.assertFalse(interpretar_si_no(texto))

    def test_devuelve_none_si_no_entiende(self) -> None:
        self.assertIsNone(interpretar_si_no("tal vez"))


if __name__ == "__main__":
    unittest.main()
