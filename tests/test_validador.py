
import pytest
from src.validador import validar_maquina


# Cria uma máquina válida para utilizar nos testes.
def criar_dados():
    return {
        "estados": ["q0", "q1", "qf"],
        "alfabeto_entrada": ["a", "b"],
        "alfabeto_fita": ["a", "b", "X", "_"],
        "estado_inicial": "q0",
        "estados_finais": ["qf"],
        "transicoes": {
            ("q0", "a"): ("q1", "X", "D"),
            ("q1", "b"): ("qf", "b", "D")
        }
    }


def validar(dados):
    return validar_maquina(**dados)


def test_maquina_valida():
    dados = criar_dados()

    assert validar(dados) is True


def test_sem_estados():
    dados = criar_dados()
    dados["estados"] = []

    with pytest.raises(ValueError):
        validar(dados)


def test_estados_repetidos():
    dados = criar_dados()
    dados["estados"] = ["q0", "q0", "qf"]

    with pytest.raises(ValueError):
        validar(dados)


def test_simbolos_invalidos():
    dados = criar_dados()
    dados["alfabeto_fita"] = ["abc", "_"]

    with pytest.raises(ValueError):
        validar(dados)


def test_simbolos_repetidos():
    dados = criar_dados()
    dados["alfabeto_entrada"] = ["a", "a"]

    with pytest.raises(ValueError):
        validar(dados)


def test_branco_ausente():
    dados = criar_dados()
    dados["alfabeto_fita"] = ["a", "b", "X"]

    with pytest.raises(ValueError):
        validar(dados)


def test_entrada_fora_da_fita():
    dados = criar_dados()
    dados["alfabeto_entrada"] = ["a", "c"]

    with pytest.raises(ValueError):
        validar(dados)


def test_branco_no_alfabeto_de_entrada():
    dados = criar_dados()
    dados["alfabeto_entrada"] = ["a", "_"]

    with pytest.raises(ValueError):
        validar(dados)


def test_estado_inicial_inexistente():
    dados = criar_dados()
    dados["estado_inicial"] = "q9"

    with pytest.raises(ValueError):
        validar(dados)


def test_estado_final_inexistente():
    dados = criar_dados()
    dados["estados_finais"] = ["q9"]

    with pytest.raises(ValueError):
        validar(dados)


def test_estado_origem_inexistente():
    dados = criar_dados()
    dados["transicoes"] = {
        ("q9", "a"): ("q1", "X", "D")
    }

    with pytest.raises(ValueError):
        validar(dados)


def test_estado_destino_inexistente():
    dados = criar_dados()
    dados["transicoes"] = {
        ("q0", "a"): ("q9", "X", "D")
    }

    with pytest.raises(ValueError):
        validar(dados)


def test_simbolo_leitura_invalido():
    dados = criar_dados()
    dados["transicoes"] = {
        ("q0", "z"): ("q1", "X", "D")
    }

    with pytest.raises(ValueError):
        validar(dados)


def test_simbolo_escrita_invalido():
    dados = criar_dados()
    dados["transicoes"] = {
        ("q0", "a"): ("q1", "Z", "D")
    }

    with pytest.raises(ValueError):
        validar(dados)


def test_direcao_invalida():
    dados = criar_dados()
    dados["transicoes"] = {
        ("q0", "a"): ("q1", "X", "C")
    }

    with pytest.raises(ValueError):
        validar(dados)


def test_chave_transicao_invalida():
    dados = criar_dados()
    dados["transicoes"] = {
        ("q0",): ("q1", "X", "D")
    }

    with pytest.raises(ValueError):
        validar(dados)


def test_valor_transicao_invalido():
    dados = criar_dados()
    dados["transicoes"] = {
        ("q0", "a"): ("q1", "X")
    }

    with pytest.raises(ValueError):
        validar(dados)
