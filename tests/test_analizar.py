"""Pruebas del analizador. Ejecutar desde la raíz del repo:  python -m unittest discover -s tests"""
import json
import re
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "unslop" / "scripts"))

import analizar  # noqa: E402

PRUEBAS = RAIZ / "pruebas"


def leer(nombre: str) -> str:
    return (PRUEBAS / nombre).read_text(encoding="utf-8")


class TestPatrones(unittest.TestCase):
    def test_json_valido_y_regex_compilan(self):
        datos = json.loads((RAIZ / "unslop" / "scripts" / "patrones.json").read_text(encoding="utf-8"))
        for lang in ("es", "en"):
            self.assertGreater(len(datos[lang]), 20)
            for p in datos[lang]:
                re.compile(p["re"])
                self.assertIn(p["peso"], (1, 2, 3), p["re"])
                self.assertTrue(p["sug"])

    def test_frases_tipicas_es(self):
        casos = [
            "En el mundo actual, todo cambia.",
            "Cabe destacar que el sistema funciona.",
            "La tecnología juega un papel fundamental en la sociedad.",
            "No se trata solo de tecnología, sino de personas.",
            "Diversos estudios señalan que mejora el rendimiento.",
            "Espero que esta información te sea útil.",
            "Contrario a lo que muchos creen, el problema es otro.",
            "¿El resultado? Un aumento de ventas.",
        ]
        for frase in casos:
            r = analizar.analizar(frase, "es")
            self.assertTrue(r["hallazgos"], f"no detectó: {frase}")

    def test_frases_tipicas_en(self):
        casos = [
            "In today's fast-paced digital landscape, things change.",
            "It's important to note that this matters.",
            "This plays a pivotal role in growth.",
            "Let's delve into the details.",
            "It is not just a tool, it's a mindset.",
            "I hope this helps!",
        ]
        for frase in casos:
            r = analizar.analizar(frase, "en")
            self.assertTrue(r["hallazgos"], f"no detectó: {frase}")


class TestAnalisis(unittest.TestCase):
    def test_ia_puntua_mas_que_humano(self):
        ia = analizar.analizar(leer("ia-es.txt"))
        hu = analizar.analizar(leer("humano-es.txt"))
        self.assertEqual(ia["idioma"], "es")
        self.assertGreaterEqual(ia["indice"], 60)
        self.assertLess(hu["indice"], 25)
        self.assertGreater(hu["metricas"]["cv_oraciones"], ia["metricas"]["cv_oraciones"])

    def test_humano_sin_hallazgos_graves(self):
        hu = analizar.analizar(leer("humano-es.txt"))
        self.assertFalse([h for h in hu["hallazgos"] if h["peso"] == 3])

    def test_zonas_calientes(self):
        ia = analizar.analizar(leer("ia-es.txt"))
        self.assertTrue(ia["zonas_calientes"])
        self.assertGreater(ia["zonas_calientes"][0]["puntaje"], 0)

    def test_detecta_idioma_en(self):
        r = analizar.analizar("The results of the study show that the method is useful for most of the cases that were tested in the lab.")
        self.assertEqual(r["idioma"], "en")

    def test_homoglifos_y_simbolos(self):
        # е cirílica dentro de una palabra latina -> aviso
        r = analizar.analizar("Este es un tеxto con una letra cambiada.", "es")
        self.assertTrue(any("homoglifos" in a for a in r["avisos"]))
        # Ω y α sueltos en un informe técnico -> sin aviso
        r = analizar.analizar("Usamos R = 10 kΩ y un ángulo α de 30 grados.", "es")
        self.assertFalse(any("homoglifos" in a for a in r["avisos"]))

    def test_invisibles(self):
        r = analizar.analizar("Texto​ con​ espacios invisibles.", "es")
        self.assertTrue(any("invisibles" in a for a in r["avisos"]))

    def test_titulos_mayusculas(self):
        r = analizar.analizar("La Importancia De La Inteligencia Artificial\n\nTexto normal del ensayo.", "es")
        self.assertEqual(r["metricas"]["titulos_mayuscula_cada_palabra"], 1)

    def test_segmentos_detectan_tramo_de_ia(self):
        r = analizar.completo(leer("mixto-es.txt"))
        segs = r["segmentos"]
        self.assertGreaterEqual(len(segs), 2)
        self.assertLess(segs[0]["indice"], 25)          # la mitad humana queda limpia
        self.assertGreaterEqual(segs[-1]["indice"], 50)  # la mitad de IA queda caliente
        self.assertFalse(r["veredicto"]["listo"])

    def test_veredicto_texto_humano(self):
        r = analizar.completo(leer("humano-es.txt"))
        self.assertTrue(r["veredicto"]["listo"], r["veredicto"]["pendientes"])

    def test_marcadores_pendientes(self):
        r = analizar.completo(leer("humano-es.txt") + "\n\n[COMPLETAR: un ejemplo propio]")
        self.assertTrue(any("marcadores" in p for p in r["veredicto"]["pendientes"]))

    def test_patrones_propios(self):
        with tempfile.TemporaryDirectory() as tmp:
            carpeta = Path(tmp) / ".claude" / "unslop"
            carpeta.mkdir(parents=True)
            (carpeta / "patrones-propios.json").write_text(json.dumps(
                {"es": [{"cat": "propio", "re": "\\bfrase rarísima\\b", "peso": 2, "sug": "x"}]}), encoding="utf-8")
            original = analizar.Path.home
            analizar.Path.home = staticmethod(lambda: Path(tmp))
            try:
                r = analizar.analizar("Esta es una frase rarísima en el texto.", "es")
            finally:
                analizar.Path.home = original
        self.assertTrue(any(h["cat"] == "propio" for h in r["hallazgos"]))

    def test_lee_docx(self):
        parrafos = leer("ia-es.txt").split("\n\n")
        cuerpo = "".join(f'<w:p><w:r><w:t xml:space="preserve">{p}</w:t></w:r></w:p>' for p in parrafos)
        xml = ('<?xml version="1.0" encoding="UTF-8"?><w:document xmlns:w="http://schemas.openxmlformats.org/'
               f'wordprocessingml/2006/main"><w:body>{cuerpo}</w:body></w:document>')
        with tempfile.TemporaryDirectory() as tmp:
            ruta = Path(tmp) / "prueba.docx"
            with zipfile.ZipFile(ruta, "w") as z:
                z.writestr("word/document.xml", xml)
            texto = analizar.leer(str(ruta))
        self.assertEqual(analizar.analizar(texto)["indice"], analizar.analizar(leer("ia-es.txt"))["indice"])


if __name__ == "__main__":
    unittest.main()
