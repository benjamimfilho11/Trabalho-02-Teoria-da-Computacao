
import json
import pytest
from src.leitor import carregar_maquina


# Cria um arquivo JSON válido para os testes.
def criar_json(caminho):
    dados = {
        "estados": ["q0", "q1", "qf"],
        "alfabeto_entrada": ["a", "b"],
        "alfabeto_fita": ["a", "b", "X", "_"],
        "estado_inicial": "q0",
        "estados_finais": ["qf"],
        "transicoes": [
            ["q0", "a", "q1", "X", "D"],
            ["q1", "b", "qf", "b", "D"]
        ],
        "cadeias_teste": ["ab", "a", ""]
    }

    with open(caminho, "w", encoding="utf-8") as arquivo:
        json.dump(dados, arquivo)

    return dados


def test_carregamento(tmp_path):
    caminho = tmp_path / "maquina.json"
    criar_json(caminho)

    dados = carregar_maquina(caminho)

    assert dados["estado_inicial"] == "q0"
    assert dados["estados_finais"] == ["qf"]
    assert dados["cadeias_teste"] == ["ab", "a", ""]

def test_conversao_transicoes(tmp_path):
    caminho = tmp_path / "maquina.json"
    criar_json(caminho)

    dados = carregar_maquina(caminho)

    assert dados["transicoes"][("q0", "a")] == ("q1", "X", "D")


def test_arquivo_inexistente(tmp_path):
    caminho = tmp_path / "inexistente.json"

    with pytest.raises(FileNotFoundError):
        carregar_maquina(caminho)


def test_json_invalido(tmp_path):
    caminho = tmp_path / "invalido.json"
    caminho.write_text("{json invalido", encoding="utf-8")

    with pytest.raises(ValueError):
        carregar_maquina(caminho)


def test_campo_ausente(tmp_path):
    caminho = tmp_path / "incompleto.json"

    dados = criar_json(caminho)
    del dados["estado_inicial"]

    caminho.write_text(json.dumps(dados), encoding="utf-8")

    with pytest.raises(ValueError):
        carregar_maquina(caminho)


def test_transicao_invalida(tmp_path):
    caminho = tmp_path / "transicao.json"

    dados = criar_json(caminho)
    dados["transicoes"] = [["q0", "a", "q1"]]

    caminho.write_text(json.dumps(dados), encoding="utf-8")

    with pytest.raises(ValueError):
        carregar_maquina(caminho)


def test_transicoes_duplicadas(tmp_path):
    caminho = tmp_path / "duplicadas.json"

    dados = criar_json(caminho)
    dados["transicoes"].append(
        ["q0", "a", "qf", "b", "D"]
    )

    caminho.write_text(json.dumps(dados), encoding="utf-8")

    with pytest.raises(ValueError):
        carregar_maquina(caminho)


def test_cadeias_invalidas(tmp_path):
    caminho = tmp_path / "cadeias.json"

    dados = criar_json(caminho)
    dados["cadeias_teste"] = ["ab", 123]

    caminho.write_text(json.dumps(dados), encoding="utf-8")

    with pytest.raises(ValueError):
        carregar_maquina(caminho)


def test_cadeias_nao_sao_lista(tmp_path):
    caminho = tmp_path / "cadeias.json"

    dados = criar_json(caminho)
    dados["cadeias_teste"] = "ab"

    caminho.write_text(json.dumps(dados), encoding="utf-8")

    with pytest.raises(ValueError):
        carregar_maquina(caminho)


def test_maquina_com_estado_invalido(tmp_path):
    caminho = tmp_path / "estado.json"

    dados = criar_json(caminho)
    dados["estado_inicial"] = "q9"

    caminho.write_text(json.dumps(dados), encoding="utf-8")

    with pytest.raises(ValueError):
        carregar_maquina(caminho)
