
import pytest
from src.maquina_turing import MaquinaTuring


# Cria uma máquina simples para utilizar nos testes.
def criar_maquina(transicoes, estados_finais=None):
    return MaquinaTuring(
        estados=["q0", "q1", "qf"],
        alfabeto_entrada=["a", "b"],
        alfabeto_fita=["a", "b", "X", "_"],
        estado_inicial="q0",
        estados_finais=estados_finais or ["qf"],
        transicoes=transicoes
    )


def test_aceitacao():
    transicoes = {
        ("q0", "a"): ("q1", "a", "D"),
        ("q1", "b"): ("qf", "b", "D")
    }

    maquina = criar_maquina(transicoes)
    resultado = maquina.executar("ab")

    assert resultado["resultado"] == "ACEITA"
    assert resultado["passos"] == 2


def test_rejeicao():
    transicoes = {
        ("q0", "a"): ("q1", "a", "D")
    }

    maquina = criar_maquina(transicoes)
    resultado = maquina.executar("b")

    assert resultado["resultado"] == "REJEITADA"


def test_escrita_na_fita():
    transicoes = {
        ("q0", "a"): ("qf", "X", "D")
    }

    maquina = criar_maquina(transicoes)
    resultado = maquina.executar("a")

    assert resultado["historico"][-1]["fita"][0] == "X"


def test_movimentacao_direita():
    transicoes = {
        ("q0", "a"): ("qf", "a", "D")
    }

    maquina = criar_maquina(transicoes)
    resultado = maquina.executar("a")

    assert resultado["historico"][-1]["cabeca"] == 1


def test_movimentacao_esquerda():
    transicoes = {
        ("q0", "a"): ("qf", "a", "E")
    }

    maquina = criar_maquina(transicoes)
    resultado = maquina.executar("a")

    assert resultado["historico"][-1]["cabeca"] == -1


def test_entrada_vazia():
    maquina = criar_maquina({}, estados_finais=["q0"])
    resultado = maquina.executar("")

    assert resultado["resultado"] == "ACEITA"
    assert resultado["passos"] == 0


def test_estado_inicial_final():
    maquina = criar_maquina({}, estados_finais=["q0"])
    resultado = maquina.executar("ab")

    assert resultado["resultado"] == "ACEITA"
    assert resultado["passos"] == 0


def test_limite_de_execucao():
    transicoes = {
        ("q0", "a"): ("q0", "a", "D"),
        ("q0", "_"): ("q0", "_", "D")
    }

    maquina = criar_maquina(transicoes)
    resultado = maquina.executar("a", limite_passos=3)

    assert resultado["resultado"] == "LIMITE"
    assert resultado["passos"] == 3


def test_reinicializacao_da_maquina():
    transicoes = {
        ("q0", "a"): ("qf", "X", "D")
    }

    maquina = criar_maquina(transicoes)

    resultado1 = maquina.executar("a")
    resultado2 = maquina.executar("a")

    assert resultado1["resultado"] == "ACEITA"
    assert resultado2["resultado"] == "ACEITA"

    assert resultado1["historico"][0]["fita"] == {0: "a"}
    assert resultado2["historico"][0]["fita"] == {0: "a"}


def test_entrada_invalida():
    maquina = criar_maquina({})

    with pytest.raises(TypeError):
        maquina.executar(123)


def test_limite_invalido():
    maquina = criar_maquina({})

    with pytest.raises(ValueError):
        maquina.executar("a", limite_passos=-1)
