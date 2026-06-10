"""
Global Solution 2026 - FIAP
AgroSat - Differentiated Problem Solving

Modelagem matematica para risco agricola usando leituras locais de campo.
O modelo conecta edge computing e sensoriamento remoto por meio de:
- risco hidrico polinomial;
- risco de geada exponencial;
- NDVI proxy por saturacao exponencial da luminosidade.
"""

from math import exp


def limitar(valor, minimo=0.0, maximo=1.0):
    return max(minimo, min(valor, maximo))


def ndvi_proxy(lux):
    """Funcao exponencial de saturacao para luminosidade."""
    return limitar(1 - exp(-lux / 50000))


def risco_hidrico(temperatura, umidade, lux):
    """Funcao polinomial normalizada para risco de seca/calor."""
    deficit_umidade = max(0, 45 - umidade) / 45
    excesso_calor = max(0, temperatura - 30) / 20
    fator_luz = lux / 100000

    risco = (
        0.45 * deficit_umidade ** 2
        + 0.35 * excesso_calor
        + 0.20 * fator_luz
    )
    return limitar(risco)


def risco_geada(temperatura):
    """Funcao exponencial decrescente para risco de geada."""
    if temperatura > 12:
        return 0.0

    risco = exp(-0.45 * (temperatura - 4))
    return limitar(risco)


def risco_total(temperatura, umidade, lux):
    return limitar(max(risco_hidrico(temperatura, umidade, lux), risco_geada(temperatura)))


def classificar(valor):
    if valor >= 0.75:
        return "critico"
    if valor >= 0.45:
        return "alto"
    if valor >= 0.25:
        return "moderado"
    return "baixo"


def simular_cenarios():
    cenarios = [
        ("Normal", 25, 62, 65000),
        ("Seca", 34, 28, 92000),
        ("Geada", 3, 88, 18000),
        ("Calor", 39, 42, 86000),
        ("Umidade alta", 22, 91, 44000),
    ]

    linhas = []
    for nome, temperatura, umidade, lux in cenarios:
        risco = risco_total(temperatura, umidade, lux)
        linhas.append({
            "cenario": nome,
            "temperatura": temperatura,
            "umidade": umidade,
            "lux": lux,
            "ndvi_proxy": ndvi_proxy(lux),
            "risco": risco,
            "classe": classificar(risco),
        })

    return linhas


def imprimir_tabela():
    print("Cenario       Temp  Umid   Lux    NDVI  Risco Classe")
    print("-" * 58)

    for linha in simular_cenarios():
        print(
            f"{linha['cenario']:<12s} "
            f"{linha['temperatura']:>5.1f} "
            f"{linha['umidade']:>5.1f} "
            f"{linha['lux']:>6d} "
            f"{linha['ndvi_proxy']:>5.2f} "
            f"{linha['risco']:>5.2f} "
            f"{linha['classe']}"
        )


if __name__ == "__main__":
    imprimir_tabela()
