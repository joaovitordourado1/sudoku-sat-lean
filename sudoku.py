from itertools import combinations, product

from pysat.solvers import Glucose4

DIGITOS = range(1, 10)
INDICES = range(9)


def variavel(linha, coluna, digito):
    """Coordenadas de 0 a 8 e dígito de 1 a 9."""
    qi, i = divmod(linha, 3)
    qj, j = divmod(coluna, 3)
    return (((qi * 3 + qj) * 3 + i) * 3 + j) * 9 + digito


def validar(tabuleiro):
    if not isinstance(tabuleiro, (list, tuple)) or len(tabuleiro) != 9:
        raise ValueError("O tabuleiro precisa ter 9 linhas.")
    for i, linha in enumerate(tabuleiro, 1):
        if not isinstance(linha, (list, tuple)) or len(linha) != 9:
            raise ValueError(f"A linha {i} precisa ter 9 células.")
        for j, valor in enumerate(linha, 1):
            if type(valor) is not int or not 0 <= valor <= 9:
                raise ValueError(f"A célula ({i}, {j}) requer um inteiro de 0 a 9.")


def no_maximo_um(literais):
    for a, b in combinations(literais, 2):
        yield [-a, -b]


def unidades():
    for i in INDICES:
        yield [(i, j) for j in INDICES]
        yield [(j, i) for j in INDICES]
    for l, c in product(range(0, 9, 3), repeat=2):
        yield [(l + i, c + j) for i, j in product(range(3), repeat=2)]


def clausulas(tabuleiro):
    for l, c in product(INDICES, repeat=2):
        candidatos = [variavel(l, c, d) for d in DIGITOS]
        yield candidatos
        yield from no_maximo_um(candidatos)
        if tabuleiro[l][c]:
            yield [variavel(l, c, tabuleiro[l][c])]
    for unidade in unidades():
        for d in DIGITOS:
            yield from no_maximo_um(variavel(l, c, d) for l, c in unidade)


def resolver(tabuleiro):
    """Devolve uma solução, None para UNSAT ou ValueError para entrada inválida."""
    validar(tabuleiro)
    with Glucose4(bootstrap_with=clausulas(tabuleiro)) as solver:
        if not solver.solve():
            return None
        verdadeiros = {x for x in solver.get_model() if x > 0}
    return [[next(d for d in DIGITOS if variavel(l, c, d) in verdadeiros)
             for c in INDICES] for l in INDICES]


def mostrar(tabuleiro):
    if tabuleiro is None:
        print("UNSAT — sem solução.")
        return
    for l, linha in enumerate(tabuleiro):
        if l in (3, 6):
            print("------+-------+------")
        partes = [" ".join(str(d) if d else "." for d in linha[j:j + 3])
                  for j in (0, 3, 6)]
        print(" | ".join(partes))


OFICIAL = [list(map(int, linha)) for linha in (
    "530070000", "600195000", "098000060",
    "800060003", "400803001", "700020006",
    "060000280", "000419005", "000080079",
)]
