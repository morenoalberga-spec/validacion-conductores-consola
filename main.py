from __future__ import annotations

from dataclasses import dataclass
from difflib import get_close_matches
from time import perf_counter
import re


MIN_SLEEP_HOURS = 6.0

AFIRMATIVOS = {
    "si",
    "sí",
    "s",
    "y",
    "yes",
    "ok",
    "claro",
    "correcto",
    "verdadero",
    "1",
}
NEGATIVOS = {
    "no",
    "n",
    "false",
    "falso",
    "0",
}


@dataclass
class EvaluacionConductor:
    apto: bool
    razones: list[str]


def evaluar_conductor(licencia_vigente: bool, alcohol_negativo: bool, horas_sueno: float) -> EvaluacionConductor:
    razones: list[str] = []

    if not licencia_vigente:
        razones.append("Licencia no vigente")
    if not alcohol_negativo:
        razones.append("Prueba de alcohol positiva")
    if horas_sueno < MIN_SLEEP_HOURS:
        razones.append(f"Horas de sueño insuficientes (< {MIN_SLEEP_HOURS:g})")

    return EvaluacionConductor(apto=not razones, razones=razones)


def normalizar_texto(valor: str) -> str:
    limpio = valor.strip().lower()
    limpio = limpio.replace("á", "a").replace("é", "e").replace("í", "i").replace("ó", "o").replace("ú", "u")
    limpio = re.sub(r"[^a-z0-9\s]", "", limpio)
    return limpio


def interpretar_si_no(valor: str) -> bool | None:
    normalizado = normalizar_texto(valor)
    if not normalizado:
        return None

    token = normalizado.split()[0]

    if token in AFIRMATIVOS:
        return True
    if token in NEGATIVOS:
        return False

    cercanos_si = get_close_matches(token, list(AFIRMATIVOS), n=1, cutoff=0.8)
    if cercanos_si:
        return True

    cercanos_no = get_close_matches(token, list(NEGATIVOS), n=1, cutoff=0.8)
    if cercanos_no:
        return False

    return None


def pedir_si_no(prompt: str) -> bool:
    while True:
        valor = input(prompt)
        interpretado = interpretar_si_no(valor)
        if interpretado is not None:
            return interpretado
        print("No pude entender la respuesta. Escribe algo como: si/no, sí/no, yes/no, s/n.")


def pedir_horas_sueno() -> float:
    while True:
        raw = input("Horas de sueño (últimas 24 h): ").strip().replace(",", ".")
        try:
            horas = float(raw)
        except ValueError:
            print("Entrada inválida. Ingresa un número, por ejemplo 7.5")
            continue

        if horas < 0:
            print("Las horas no pueden ser negativas.")
            continue
        if horas > 24:
            print("Las horas de sueño no pueden superar 24 en un día.")
            continue
        return horas


def main() -> None:
    inicio = perf_counter()

    print("=== Validación de Conductor ===")
    licencia_vigente = pedir_si_no("¿Licencia vigente? (si/no): ")
    alcohol_negativo = pedir_si_no("¿Prueba de alcohol negativa? (si/no): ")
    horas_sueno = pedir_horas_sueno()

    evaluacion = evaluar_conductor(licencia_vigente, alcohol_negativo, horas_sueno)

    if evaluacion.apto:
        print("\nResultado: APTO")
    else:
        print("\nResultado: NO APTO")
        print("Motivos:")
        for razon in evaluacion.razones:
            print(f"- {razon}")

    duracion = perf_counter() - inicio
    print(f"Tiempo de procesamiento: {duracion:.4f}s")


if __name__ == "__main__":
    main()
