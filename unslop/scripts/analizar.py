#!/usr/bin/env python3
"""
analizar.py - Diagnóstico de patrones típicos de texto generado por IA.

Solo usa la biblioteca estándar de Python (3.9+). No envía nada a internet.

Uso:
    python analizar.py texto.txt                 # informe legible
    python analizar.py trabajo.docx --lang es    # también lee .docx y .md
    python analizar.py texto.txt --json          # salida JSON
    python analizar.py antes.txt --comparar despues.txt
    type texto.txt | python analizar.py -        # desde stdin

El "índice de patrones" (0-100) es una heurística propia de esta skill:
NO es el porcentaje de Turnitin, GPTZero ni de ningún otro detector. Sirve
para comparar un borrador contra su versión reescrita y ver qué falta pulir.
"""
from __future__ import annotations

import argparse
import json
import math
import re
import statistics
import sys
import unicodedata
import zipfile
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).resolve().parent

# ---------------------------------------------------------------- lectura

def leer_docx(ruta: Path) -> str:
    with zipfile.ZipFile(ruta) as z:
        xml = z.read("word/document.xml").decode("utf-8", errors="ignore")
    xml = re.sub(r"</w:p>", "\n\n", xml)
    xml = re.sub(r"<w:tab/>", "\t", xml)
    xml = re.sub(r"<w:br/>", "\n", xml)
    texto = re.sub(r"<[^>]+>", "", xml)
    for ent, ch in (("&amp;", "&"), ("&lt;", "<"), ("&gt;", ">"), ("&quot;", '"'), ("&apos;", "'")):
        texto = texto.replace(ent, ch)
    return re.sub(r"\n{3,}", "\n\n", texto).strip()


def leer(origen: str) -> str:
    if origen == "-":
        return sys.stdin.read()
    ruta = Path(origen)
    if ruta.suffix.lower() == ".docx":
        return leer_docx(ruta)
    datos = ruta.read_bytes()
    for cod in ("utf-8-sig", "utf-16", "cp1252", "latin-1"):
        try:
            return datos.decode(cod)
        except UnicodeDecodeError:
            continue
    return datos.decode("utf-8", errors="ignore")

# ---------------------------------------------------------------- utilidades

STOP_ES = set("de la que el en y a los se del las un por con no una su para es al lo como más o pero sus le ha me si sin sobre este ya entre cuando todo esta ser son dos también fue había era muy años hasta desde está mi porque qué sólo solo han yo hay vez puede todos así nos ni parte tiene él uno donde bien tiempo mismo ese ahora cada e vida otro después te otros aunque esa eso hace otra gobierno tan durante siempre día tanto ella tres sí dijo sido gran país según menos mundo año antes estado".split())
STOP_EN = set("the of and to a in is that it for on as with was be by this are or from at an not have has but which their they its can more also these been will such into than other were one all may would there them some what about when only".split())


def detectar_idioma(texto: str) -> str:
    palabras = re.findall(r"[a-záéíóúñü]+", texto.lower())
    es = sum(1 for p in palabras if p in STOP_ES)
    en = sum(1 for p in palabras if p in STOP_EN)
    return "en" if en > es * 1.2 else "es"


ABREV = "".join(r"(?<!\b" + a.replace(".", r"\.") + r"\.)" for a in ("Sr", "Sra", "Dr", "Dra", "pp", "p", "al", "vs", "etc", "ej", "Mr", "Mrs", "ed", "cap", "núm", "fig", "i.e", "e.g", "Ud", "Uds", "aprox"))
RE_ORACION = re.compile(ABREV + r"(?<=[.!?…])[\"”»')\]]*\s+(?=[¿¡\"“«(\[]?[A-ZÁÉÍÓÚÑ0-9])")


def parrafos(texto: str) -> list[str]:
    bloques = [b.strip() for b in re.split(r"\n\s*\n", texto) if b.strip()]
    # Ignora títulos sueltos (líneas cortas sin punto final) y viñetas para el ritmo
    return [b for b in bloques if len(b.split()) >= 12 and not re.match(r"^\s*([#>*\-•]|\d+[.)])\s", b)]


def oraciones(texto: str) -> list[str]:
    salida: list[str] = []
    for p in parrafos(texto):
        p = re.sub(r"\s+", " ", p)
        salida.extend(o.strip() for o in RE_ORACION.split(p) if len(o.split()) >= 2)
    return salida


def palabras(texto: str) -> list[str]:
    return re.findall(r"[A-Za-zÁÉÍÓÚÜÑáéíóúüñ0-9]+(?:['’-][A-Za-zÁÉÍÓÚÜÑáéíóúüñ]+)*", texto)


def cv(valores: list[int]) -> float:
    if len(valores) < 2:
        return 0.0
    m = statistics.mean(valores)
    return statistics.pstdev(valores) / m if m else 0.0


def mattr(tokens: list[str], ventana: int = 100) -> float:
    """Moving-Average Type-Token Ratio: diversidad léxica independiente de la longitud."""
    t = [x.lower() for x in tokens]
    if len(t) < ventana:
        return len(set(t)) / len(t) if t else 0.0
    ratios = [len(set(t[i:i + ventana])) / ventana for i in range(0, len(t) - ventana + 1, 10)]
    return statistics.mean(ratios)


def linea_de(texto: str, pos: int) -> int:
    return texto.count("\n", 0, pos) + 1

# ---------------------------------------------------------------- análisis

def es_emoji(ch: str) -> bool:
    cp = ord(ch)
    return (0x1F300 <= cp <= 0x1FAFF) or (0x2600 <= cp <= 0x27BF) or cp in (0x2705, 0x2728, 0x274C, 0x2B50)


def analizar(texto: str, lang: str | None = None) -> dict:
    lang = lang or detectar_idioma(texto)
    patrones = json.loads((AQUI / "patrones.json").read_text(encoding="utf-8"))[lang]

    toks = palabras(texto)
    n = max(len(toks), 1)
    por_mil = 1000 / n
    ors = oraciones(texto)
    largos = [len(palabras(o)) for o in ors]
    pars = parrafos(texto)
    largos_par = [len(palabras(p)) for p in pars]

    # --- léxico
    hallazgos = []
    puntos_lex = 0.0
    por_cat: Counter = Counter()
    candidatos = []
    for pat in patrones:
        for m in re.finditer(pat["re"], texto, flags=re.IGNORECASE | re.MULTILINE):
            candidatos.append((pat, m))
    # Si dos patrones se solapan (p. ej. "juega un papel fundamental" y "papel fundamental"),
    # se cuenta solo el de mayor peso.
    candidatos.sort(key=lambda c: (-c[0]["peso"], c[1].start()))
    ocupado: list[tuple[int, int]] = []
    for pat, m in candidatos:
        a, b = m.span()
        if any(a < y and x < b for x, y in ocupado) and pat["cat"] != "conector-inicio":
            continue
        ocupado.append((a, b))
        hallazgos.append({
            "linea": linea_de(texto, m.start()),
            "cat": pat["cat"],
            "texto": m.group(0).strip(" .!?\n")[:90],
            "peso": pat["peso"],
            "sug": pat["sug"],
        })
        puntos_lex += pat["peso"]
        por_cat[pat["cat"]] += 1
    hallazgos.sort(key=lambda h: (h["linea"], -h["peso"]))

    # --- ritmo (burstiness)
    cv_or = cv(largos)
    cv_par = cv(largos_par)
    banda = sum(1 for l in largos if 14 <= l <= 30) / len(largos) if largos else 0
    cortas = sum(1 for l in largos if l <= 8) / len(largos) if largos else 0
    largas = sum(1 for l in largos if l >= 35) / len(largos) if largos else 0

    # --- arranques repetidos
    inicios = Counter(" ".join(palabras(o)[:2]).lower() for o in ors if len(palabras(o)) >= 2)
    inicios_rep = {k: v for k, v in inicios.items() if v >= 3}
    conectores_ini = len(re.findall(
        r"(?:^|[.!?]\s+)(Además|Asimismo|Por otro lado|Por otra parte|No obstante|Sin embargo|Igualmente|Finalmente|Adicionalmente|De esta manera|De este modo|Por lo tanto|En consecuencia|En este sentido|Moreover|Furthermore|Additionally|However|Consequently|Overall|Ultimately)\b",
        texto, flags=re.MULTILINE))
    ratio_conectores = conectores_ini / len(ors) if ors else 0

    # --- tríadas "X, Y y Z"
    triadas = len(re.findall(
        r"\b[\wáéíóúñ]+(?: [\wáéíóúñ]+)?, [\wáéíóúñ]+(?: [\wáéíóúñ]+)?,? (?:y|e|and) [\wáéíóúñ]+", texto, flags=re.IGNORECASE))

    # --- tipografía y formato
    rayas = texto.count("—") + texto.count(" – ")
    negritas = len(re.findall(r"\*\*[^*\n]+\*\*", texto))
    titulos = len(re.findall(r"(?m)^#{1,6}\s", texto))
    vinetas = len(re.findall(r"(?m)^\s*([-*•]|\d+[.)])\s", texto))
    vineta_negrita = len(re.findall(r"(?m)^\s*([-*•]|\d+[.)])\s+\*\*[^*]+\*\*\s*:", texto))
    emojis = sum(1 for ch in texto if es_emoji(ch))
    comillas_curvas = sum(texto.count(c) for c in "“”‘’") if lang == "en" else 0
    dos_puntos = texto.count(":")
    invisibles = sum(1 for ch in texto if unicodedata.category(ch) == "Cf")
    homoglifos = len(re.findall(r"[Ѐ-ӿͰ-Ͽ]", texto)) if lang in ("es", "en") else 0

    # --- señales humanas (presencia = buena señal)
    primera_persona = len(re.findall(
        r"\b(yo|me|mi|mis|nosotros|nos|nuestro|nuestra|creo|pienso|considero|noté|encontré|hice|I|my|me|we|our|I'm|I've)\b", texto))
    preguntas = texto.count("?")
    parentesis = texto.count("(")
    numeros = len(re.findall(r"\b\d+(?:[.,]\d+)?\s?%?", texto))
    diversidad = mattr(toks)

    # ---------------------------------------------------- puntuación 0-100
    # Cada componente aporta como máximo su tope; el total se recorta a 100.
    comp = {}
    comp["lexico"] = min(35, puntos_lex * por_mil * 1.2)
    comp["ritmo"] = 0.0
    if len(largos) >= 5:
        comp["ritmo"] = min(20, max(0, (0.55 - cv_or) * 45) + max(0, (banda - 0.55) * 20))
    comp["parrafos"] = min(8, max(0, (0.35 - cv_par) * 30)) if len(largos_par) >= 4 else 0.0
    comp["conectores"] = min(10, max(0, (ratio_conectores - 0.12) * 50))
    comp["triadas"] = min(7, max(0, triadas * por_mil - 2) * 1.5)
    comp["formato"] = min(12, rayas * por_mil * 1.2 + negritas * 0.8 + emojis * 1.5 + vineta_negrita * 1.5 + comillas_curvas * 0.1)
    comp["inicios"] = min(5, sum(v - 2 for v in inicios_rep.values()) * 1.5)
    bono_humano = min(10, (2 if primera_persona else 0) + (2 if preguntas else 0) + min(3, parentesis) + min(3, numeros * por_mil / 3))
    indice = max(0, min(100, round(sum(comp.values()) - bono_humano * 0.6)))

    nivel = "bajo" if indice < 25 else "medio" if indice < 50 else "alto" if indice < 75 else "muy alto"

    avisos = []
    if n < 300:
        avisos.append("Texto corto (<300 palabras): las métricas de ritmo son poco fiables; Turnitin no evalúa textos tan cortos.")
    if invisibles:
        avisos.append(f"Hay {invisibles} caracteres invisibles (zero-width, BOM, etc.). Bórralos: los detectores los marcan como manipulación.")
    if homoglifos:
        avisos.append(f"Hay {homoglifos} letras cirílicas/griegas mezcladas (homoglifos). Turnitin los detecta como manipulación: corrígelos.")

    return {
        "idioma": lang,
        "indice": indice,
        "nivel": nivel,
        "componentes": {k: round(v, 1) for k, v in comp.items()} | {"bono_humano": round(bono_humano, 1)},
        "metricas": {
            "palabras": len(toks),
            "oraciones": len(ors),
            "parrafos": len(largos_par),
            "media_palabras_oracion": round(statistics.mean(largos), 1) if largos else 0,
            "cv_oraciones": round(cv_or, 2),
            "pct_oraciones_14_30": round(banda * 100),
            "pct_oraciones_cortas_<=8": round(cortas * 100),
            "pct_oraciones_largas_>=35": round(largas * 100),
            "cv_parrafos": round(cv_par, 2),
            "pct_oraciones_con_conector_inicial": round(ratio_conectores * 100),
            "triadas_por_1000": round(triadas * por_mil, 1),
            "rayas_por_1000": round(rayas * por_mil, 1),
            "negritas": negritas,
            "titulos_md": titulos,
            "vinetas": vinetas,
            "vinetas_con_negrita": vineta_negrita,
            "emojis": emojis,
            "dos_puntos": dos_puntos,
            "diversidad_lexica_mattr": round(diversidad, 3),
            "senales_humanas": {"primera_persona": primera_persona, "preguntas": preguntas, "parentesis": parentesis, "cifras": numeros},
        },
        "inicios_repetidos": inicios_rep,
        "categorias": dict(por_cat.most_common()),
        "hallazgos": hallazgos,
        "avisos": avisos,
    }

# ---------------------------------------------------------------- salida

def barra(valor: float, tope: float, ancho: int = 20) -> str:
    lleno = int(round(ancho * min(valor, tope) / tope)) if tope else 0
    return "█" * lleno + "·" * (ancho - lleno)


def imprimir(r: dict, max_hallazgos: int = 60) -> None:
    m = r["metricas"]
    print(f"\n=== Diagnóstico de patrones IA ({r['idioma']}) ===")
    print(f"Índice de patrones: {r['indice']}/100  [{barra(r['indice'], 100)}]  nivel {r['nivel']}")
    print("(Heurística propia para comparar versiones; NO es el % de Turnitin.)\n")

    print("Componentes:")
    topes = {"lexico": 35, "ritmo": 20, "parrafos": 8, "conectores": 10, "triadas": 7, "formato": 12, "inicios": 5, "bono_humano": 10}
    for k, v in r["componentes"].items():
        print(f"  {k:<12} {v:>5}  [{barra(v, topes[k], 12)}]")

    print("\nRitmo y estructura:")
    print(f"  {m['palabras']} palabras, {m['oraciones']} oraciones, {m['parrafos']} párrafos")
    print(f"  media {m['media_palabras_oracion']} palabras/oración; variación (CV) {m['cv_oraciones']}  -> humano suele estar en 0.45-0.80")
    print(f"  {m['pct_oraciones_14_30']}% de oraciones entre 14 y 30 palabras (más de 60% = monótono)")
    print(f"  cortas (<=8): {m['pct_oraciones_cortas_<=8']}%   largas (>=35): {m['pct_oraciones_largas_>=35']}%")
    print(f"  variación de párrafos (CV) {m['cv_parrafos']}  -> menos de 0.30 = bloques demasiado parejos")
    print(f"  oraciones que abren con conector: {m['pct_oraciones_con_conector_inicial']}% (ideal < 12%)")
    print(f"  tríadas 'X, Y y Z' por 1000 palabras: {m['triadas_por_1000']}")
    print(f"  rayas (—) por 1000 palabras: {m['rayas_por_1000']}   negritas: {m['negritas']}   emojis: {m['emojis']}   viñetas: {m['vinetas']} ({m['vinetas_con_negrita']} con negrita inicial)")
    print(f"  diversidad léxica (MATTR): {m['diversidad_lexica_mattr']}")
    sh = m["senales_humanas"]
    print(f"  señales humanas -> 1.ª persona: {sh['primera_persona']}, preguntas: {sh['preguntas']}, paréntesis: {sh['parentesis']}, cifras: {sh['cifras']}")

    if r["inicios_repetidos"]:
        print("\nArranques de oración repetidos (3+ veces):")
        for k, v in sorted(r["inicios_repetidos"].items(), key=lambda x: -x[1]):
            print(f"  '{k}...' x{v}")

    if r["categorias"]:
        print("\nPatrones léxicos por categoría:")
        for k, v in r["categorias"].items():
            print(f"  {k:<16} {v}")

    if r["hallazgos"]:
        print(f"\nHallazgos (línea | peso | fragmento -> pista){' - primeros ' + str(max_hallazgos) if len(r['hallazgos']) > max_hallazgos else ''}:")
        for h in r["hallazgos"][:max_hallazgos]:
            print(f"  L{h['linea']:<4} {'!' * h['peso']:<3} «{h['texto']}» -> {h['sug']}")

    for a in r["avisos"]:
        print(f"\nAVISO: {a}")
    print()


def comparar(a: dict, b: dict) -> None:
    print("\n=== Comparación antes -> después ===")
    print(f"Índice: {a['indice']} -> {b['indice']}  ({b['indice'] - a['indice']:+d})")
    claves = ["palabras", "cv_oraciones", "pct_oraciones_14_30", "cv_parrafos", "pct_oraciones_con_conector_inicial", "triadas_por_1000", "rayas_por_1000", "negritas", "diversidad_lexica_mattr"]
    for k in claves:
        print(f"  {k:<36} {a['metricas'][k]!s:>7} -> {b['metricas'][k]!s:<7}")
    print(f"  {'hallazgos léxicos':<36} {len(a['hallazgos']):>7} -> {len(b['hallazgos']):<7}")
    print()


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description="Diagnóstico de patrones de texto generado por IA.")
    ap.add_argument("archivo", help="ruta a .txt/.md/.docx, o - para stdin")
    ap.add_argument("--lang", choices=["es", "en"], help="idioma (por defecto se detecta)")
    ap.add_argument("--json", action="store_true", help="salida en JSON")
    ap.add_argument("--comparar", metavar="DESPUES", help="segundo archivo para comparar antes/después")
    ap.add_argument("--max", type=int, default=60, help="máximo de hallazgos a mostrar")
    args = ap.parse_args()

    r1 = analizar(leer(args.archivo), args.lang)
    if args.comparar:
        r2 = analizar(leer(args.comparar), args.lang or r1["idioma"])
        if args.json:
            print(json.dumps({"antes": r1, "despues": r2}, ensure_ascii=False, indent=2))
        else:
            imprimir(r2, args.max)
            comparar(r1, r2)
        return
    if args.json:
        print(json.dumps(r1, ensure_ascii=False, indent=2))
    else:
        imprimir(r1, args.max)


if __name__ == "__main__":
    main()
