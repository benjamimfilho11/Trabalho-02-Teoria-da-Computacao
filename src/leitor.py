
import json
from src.validador import validar_maquina


def carregar_maquina(caminho):
    """
    Carrega a definição de uma Máquina de Turing
    a partir de um arquivo JSON.
    """

    # Abre e lê o arquivo JSON.
    try:
        with open(caminho, "r", encoding="utf-8") as arquivo:
            dados = json.load(arquivo)

    except json.JSONDecodeError:
        raise ValueError("O arquivo JSON possui formato inválido.")

    # Verifica se todos os campos obrigatórios existem.
    campos = [
        "estados",
        "alfabeto_entrada",
        "alfabeto_fita",
        "estado_inicial",
        "estados_finais",
        "transicoes",
        "cadeias_teste"
    ]

    for campo in campos:
        if campo not in dados:
            raise ValueError(f"Campo obrigatório ausente: {campo}")

    # Converte a lista de transições para um dicionário.
    transicoes = {}

    for transicao in dados["transicoes"]:

        if not isinstance(transicao, list) or len(transicao) != 5:
            raise ValueError("Transição com formato inválido.")

        estado_atual, simbolo_lido, proximo_estado, simbolo_escrito, direcao = transicao

        chave = (estado_atual, simbolo_lido)

        # Verifica se já existe uma transição para esse par.
        if chave in transicoes:
            raise ValueError("Existem transições duplicadas.")

        transicoes[chave] = (
            proximo_estado,
            simbolo_escrito,
            direcao
        )

    # Valida a definição formal da máquina.
    validar_maquina(
        estados=dados["estados"],
        alfabeto_entrada=dados["alfabeto_entrada"],
        alfabeto_fita=dados["alfabeto_fita"],
        estado_inicial=dados["estado_inicial"],
        estados_finais=dados["estados_finais"],
        transicoes=transicoes
    )

    # Verifica se a lista de cadeias está no formato correto.
    cadeias = dados["cadeias_teste"]

    if not isinstance(cadeias, list):
        raise ValueError("As cadeias de teste devem estar em uma lista.")

    if any(not isinstance(cadeia, str) for cadeia in cadeias):
        raise ValueError("Todas as cadeias de teste devem ser strings.")

    # Retorna os dados prontos para utilização.
    return {
        "estados": dados["estados"],
        "alfabeto_entrada": dados["alfabeto_entrada"],
        "alfabeto_fita": dados["alfabeto_fita"],
        "estado_inicial": dados["estado_inicial"],
        "estados_finais": dados["estados_finais"],
        "transicoes": transicoes,
        "cadeias_teste": cadeias
    }
