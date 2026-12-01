
def validar_maquina(
    estados,
    alfabeto_entrada,
    alfabeto_fita,
    estado_inicial,
    estados_finais,
    transicoes
):
    """
    Verifica se a definição da Máquina de Turing está correta.
    """

    # Verifica se os conjuntos foram informados como listas.
    if not isinstance(estados, list) or not estados:
        raise ValueError("A máquina deve possuir estados.")

    if not isinstance(alfabeto_entrada, list):
        raise ValueError("Alfabeto de entrada inválido.")

    if not isinstance(alfabeto_fita, list):
        raise ValueError("Alfabeto da fita inválido.")

    if not isinstance(estados_finais, list):
        raise ValueError("Lista de estados finais inválida.")

    if not isinstance(transicoes, dict):
        raise ValueError("Função de transição inválida.")

    # Verifica se os estados são válidos e não estão repetidos.
    if len(estados) != len(set(estados)):
        raise ValueError("Existem estados repetidos.")

    if any(not isinstance(e, str) or not e for e in estados):
        raise ValueError("Existem estados inválidos.")

    # Verifica se os símbolos possuem apenas um caractere.
    for alfabeto in [alfabeto_entrada, alfabeto_fita]:
        if any(not isinstance(s, str) or len(s) != 1 for s in alfabeto):
            raise ValueError("Os símbolos devem possuir um caractere.")

        if len(alfabeto) != len(set(alfabeto)):
            raise ValueError("Existem símbolos repetidos no alfabeto.")

    # Verifica se o branco está presente no alfabeto da fita.
    if "_" not in alfabeto_fita:
        raise ValueError("O símbolo branco (_) deve estar no alfabeto da fita.")

    # Verifica se o alfabeto de entrada está contido no alfabeto da fita.
    if not set(alfabeto_entrada).issubset(set(alfabeto_fita)):
        raise ValueError("O alfabeto de entrada deve pertencer ao alfabeto da fita.")

    # O símbolo branco não pode fazer parte da entrada.
    if "_" in alfabeto_entrada:
        raise ValueError("O símbolo branco não pode pertencer ao alfabeto de entrada.")

    # Verifica o estado inicial.
    if estado_inicial not in estados:
        raise ValueError("O estado inicial não existe.")

    # Verifica os estados finais.
    if not set(estados_finais).issubset(set(estados)):
        raise ValueError("Existe estado final não declarado.")

    # Verifica cada transição da máquina.
    for chave, valor in transicoes.items():

        if not isinstance(chave, tuple) or len(chave) != 2:
            raise ValueError("Formato inválido na chave de uma transição.")

        if not isinstance(valor, tuple) or len(valor) != 3:
            raise ValueError("Formato inválido no resultado de uma transição.")

        estado_atual, simbolo_lido = chave
        proximo_estado, simbolo_escrito, direcao = valor

        if estado_atual not in estados:
            raise ValueError("Transição utiliza estado de origem inexistente.")

        if proximo_estado not in estados:
            raise ValueError("Transição utiliza estado de destino inexistente.")

        if simbolo_lido not in alfabeto_fita:
            raise ValueError("Transição utiliza símbolo de leitura inválido.")

        if simbolo_escrito not in alfabeto_fita:
            raise ValueError("Transição utiliza símbolo de escrita inválido.")

        if direcao not in ["E", "D"]:
            raise ValueError("Direção inválida. Utilize E ou D.")

    return True
