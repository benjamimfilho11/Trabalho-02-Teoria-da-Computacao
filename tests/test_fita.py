
import pytest
from src.fita import Fita


def test_inicializacao():
    fita = Fita("abba")

    assert fita.obter_snapshot() == {
        0: "a",
        1: "b",
        2: "b",
        3: "a"
    }


def test_fita_vazia():
    fita = Fita("")

    assert fita.ler(0) == "_"


def test_leitura():
    fita = Fita("abba")

    assert fita.ler(0) == "a"
    assert fita.ler(1) == "b"
    assert fita.ler(3) == "a"


def test_expansao_direita():
    fita = Fita("ab")

    assert fita.ler(2) == "_"
    assert fita.ler(3) == "_"


def test_expansao_esquerda():
    fita = Fita("ab")

    assert fita.ler(-1) == "_"
    assert fita.ler(-2) == "_"


def test_escrita():
    fita = Fita("ab")

    fita.escrever(0, "X")

    assert fita.ler(0) == "X"


def test_sobrescrita():
    fita = Fita("ab")

    fita.escrever(1, "Y")
    fita.escrever(1, "Z")

    assert fita.ler(1) == "Z"


def test_conteudo_com_expansao():
    fita = Fita("ab")

    fita.ler(-1)
    fita.ler(2)

    assert fita.obter_conteudo(0) == ["_", "a", "b", "_"]


def test_snapshot():
    fita = Fita("ab")

    copia = fita.obter_snapshot()
    copia[0] = "X"

    assert fita.ler(0) == "a"


def test_simbolo_invalido():
    fita = Fita("ab")

    with pytest.raises(ValueError):
        fita.escrever(0, "XY")


def test_tipo_invalido():
    with pytest.raises(TypeError):
        Fita(123)


def test_branco_invalido():
    with pytest.raises(ValueError):
        Fita("ab", "XY")
