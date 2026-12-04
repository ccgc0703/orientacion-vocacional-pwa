from typing import Dict, List, Tuple

DIMENSIONES: Tuple[str, ...] = ("R", "I", "A", "S", "E", "C")
MAX_ESCALA = 5


def calcular_puntajes_riasec(
    preguntas: List[Dict],
    respuestas: Dict[int, int],
) -> Dict[str, float]:
    """
    Calcula el porcentaje (0.0 a 100.0) obtenido en cada dimensión RIASEC.
    respuestas: diccionario {id_pregunta: valor_del_1_al_5}
    """
    puntos_obtenidos = {dim: 0 for dim in DIMENSIONES}
    puntos_maximos = {dim: 0 for dim in DIMENSIONES}

    for pregunta in preguntas:
        dim = pregunta["dimension"]
        peso = pregunta.get("peso", 1)
        if dim not in puntos_obtenidos:
            continue

        puntos_maximos[dim] += MAX_ESCALA * peso
        valor = respuestas.get(pregunta["id"], 0)
        if valor > 0:
            puntos_obtenidos[dim] += valor * peso

    porcentajes: Dict[str, float] = {}
    for dim in DIMENSIONES:
        if puntos_maximos[dim] > 0:
            calculo = (puntos_obtenidos[dim] / puntos_maximos[dim]) * 100
            porcentajes[dim] = round(calculo, 1)
        else:
            porcentajes[dim] = 0.0

    return porcentajes


def obtener_top_dimensiones(
    porcentajes: Dict[str, float],
    limite: int = 3,
) -> List[Tuple[str, float]]:
    """
    Ordena las dimensiones de mayor a menor porcentaje y devuelve las top N.
    """
    ordenadas = sorted(
        porcentajes.items(),
        key=lambda item: item[1],
        reverse=True,
    )
    return ordenadas[:limite]


def recomendar_carreras(
    porcentajes: Dict[str, float],
    carreras: List[Dict],
) -> List[Dict]:
    """
    Calcula la afinidad de cada carrera según sus pesos por dimensión
    y devuelve la lista ordenada de mayor a menor afinidad.
    """
    ranking: List[Dict] = []

    for carrera in carreras:
        pesos = carrera.get("pesos", {})
        afinidad = sum(
            porcentajes.get(dim, 0.0) * float(peso)
            for dim, peso in pesos.items()
        )
        ranking.append({
            **carrera,
            "afinidad": round(afinidad, 1),
        })

    return sorted(
        ranking,
        key=lambda c: c["afinidad"],
        reverse=True,
    )