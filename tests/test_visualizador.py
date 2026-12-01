
from src.visualizador import exibir_configuracao, exibir_resultado


def criar_resultado():
    return {
        "resultado": "ACEITA",
        "passos": 1,
        "historico": [
            {
                "estado": "q0",
                "cabeca": 0,
                "fita": {0: "a", 1: "b"},
                "transicao": None
            },
            {
                "estado": "qf",
                "cabeca": 1,
                "fita": {0: "X", 1: "b"},
                "transicao": {
                    "estado_atual": "q0",
                    "simbolo_lido": "a",
                    "proximo_estado": "qf",
                    "simbolo_escrito": "X",
                    "direcao": "D"
                }
            }
        ]
    }


def test_exibir_configuracao(capsys):
    configuracao = {
        "estado": "q0",
        "cabeca": 0,
        "fita": {0: "a", 1: "b"},
        "transicao": None
    }

    exibir_configuracao(configuracao, 0)

    saida = capsys.readouterr().out

    assert "Estado: q0" in saida
    assert "Fita:" in saida
    assert "Cabeça:" in saida


def test_exibir_resultado(capsys):
    resultado = criar_resultado()

    exibir_resultado("ab", resultado)

    saida = capsys.readouterr().out

    assert "Cadeia: ab" in saida
    assert "Resultado: ACEITA" in saida
    assert "Total de transições: 1" in saida


def test_modo_rastreio(capsys):
    resultado = criar_resultado()

    exibir_resultado("ab", resultado, rastreio=True)

    saida = capsys.readouterr().out

    assert "Transição:" in saida
    assert "δ(q0, a)" in saida


def test_sem_modo_rastreio(capsys):
    resultado = criar_resultado()

    exibir_resultado("ab", resultado, rastreio=False)

    saida = capsys.readouterr().out

    assert "Transição:" not in saida


def test_entrada_vazia(capsys):
    resultado = criar_resultado()

    exibir_resultado("", resultado)

    saida = capsys.readouterr().out

    assert "Cadeia: VAZIA" in saida
