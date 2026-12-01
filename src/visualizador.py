
def exibir_configuracao(configuracao, passo):
    """
    Exibe uma configuração instantânea da máquina.
    """

    estado = configuracao["estado"]
    cabeca = configuracao["cabeca"]
    fita = configuracao["fita"]

    # Identifica os limites da fita que serão exibidos.
    inicio = min(min(fita), cabeca)
    fim = max(max(fita), cabeca)

    simbolos = []
    posicoes = []

    for posicao in range(inicio, fim + 1):
        simbolos.append(fita.get(posicao, "_"))
        posicoes.append(" ^ " if posicao == cabeca else "   ")

    print(f"\nPasso {passo}")
    print(f"Estado: {estado}")
    print("Fita:   " + "  ".join(simbolos))
    print("Cabeça: " + "  ".join(posicoes))


def exibir_resultado(entrada, resultado, rastreio=False):
    """
    Exibe todas as configurações da computação
    e o resultado final da máquina.
    """

    print("\n" + "=" * 45)
    print(f"Cadeia: {entrada if entrada else 'VAZIA'}")
    print("=" * 45)

    historico = resultado["historico"]

    for passo, configuracao in enumerate(historico):

        exibir_configuracao(configuracao, passo)

        # Exibe a transição realizada, se o modo de rastreio estiver ativo.
        transicao = configuracao["transicao"]

        if rastreio and transicao is not None:
            print(
                f"Transição: δ({transicao['estado_atual']}, "
                f"{transicao['simbolo_lido']}) = "
                f"({transicao['proximo_estado']}, "
                f"{transicao['simbolo_escrito']}, "
                f"{transicao['direcao']})"
            )

    print("\n" + "-" * 45)
    print(f"Resultado: {resultado['resultado']}")
    print(f"Total de transições: {resultado['passos']}")
    print("=" * 45)
