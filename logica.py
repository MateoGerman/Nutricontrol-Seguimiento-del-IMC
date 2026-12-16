"""Capa de lógica: cálculo del IMC, clasificación y estadísticas."""


def calcular_imc(peso, talla):
    """IMC = peso (kg) / talla (m) al cuadrado."""
    return peso / (talla ** 2)


def clasificar(imc):
    """Clasificación de la OMS para adultos."""
    if imc < 18.5:
        return "Bajo peso"
    elif imc < 25:
        return "Peso normal"
    elif imc < 30:
        return "Sobrepeso"
    elif imc < 35:
        return "Obesidad grado I"
    elif imc < 40:
        return "Obesidad grado II"
    else:
        return "Obesidad grado III"


def rango_saludable(talla):
    """Peso mínimo y máximo (kg) con IMC entre 18.5 y 24.9."""
    return 18.5 * talla ** 2, 24.9 * talla ** 2


def recomendacion(categoria):
    if categoria == "Peso normal":
        return "Mantén hábitos saludables: actividad física y alimentación variada."
    if categoria == "Bajo peso":
        return "Consulta a un profesional de la salud para evaluar tu alimentación."
    return ("Considera aumentar tu actividad física y mejorar tus hábitos "
            "alimentarios. Consulta a un profesional de la salud.")


def estadisticas(personas):
    """Devuelve el porcentaje de personas por categoría."""
    conteo = {}
    for p in personas:
        conteo[p["categoria"]] = conteo.get(p["categoria"], 0) + 1
    total = len(personas)
    return {cat: (n / total) * 100 for cat, n in conteo.items()}


def imc_promedio(personas):
    total = 0
    for p in personas:
        total += p["imc"]
    return total / len(personas)
