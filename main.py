
import argparse

from src.leitor import carregar_maquina
from src.maquina_turing import MaquinaTuring
from src.visualizador import exibir_resultado


def main():
    """
    Executa o simulador de Máquina de Turing.
    """

    # Configura os argumentos recebidos pelo terminal.
    parser = argparse.ArgumentParser(
        description="Simulador de Máquina de Turing Determinística"
    )

    parser.add_argument(
        "arquivo",
        help="Caminho do arquivo JSON da máquina"
    )

    parser.add_argument(
        "--rastreio",
        action="store_true",
        help="Exibe as transições realizadas durante a execução"
    )

    parser.add_argument(
        "--limite",
        type=int,
        default=10000,
        help="Limite máximo de transições por cadeia"
    )

    args = parser.parse_args()

    try:
        # Carrega e valida a definição da máquina.
        dados = carregar_maquina(args.arquivo)

        # Cria a Máquina de Turing.
        maquina = MaquinaTuring(
            estados=dados["estados"],
            alfabeto_entrada=dados["alfabeto_entrada"],
            alfabeto_fita=dados["alfabeto_fita"],
            estado_inicial=dados["estado_inicial"],
            estados_finais=dados["estados_finais"],
            transicoes=dados["transicoes"]
        )

        print("\nSIMULADOR DE MÁQUINA DE TURING")
        print("=" * 45)

        # Processa cada cadeia informada no arquivo.
        for cadeia in dados["cadeias_teste"]:

            # Verifica se a entrada utiliza apenas símbolos permitidos.
            if any(simbolo not in dados["alfabeto_entrada"] for simbolo in cadeia):
                print(f"\nCadeia inválida: {cadeia!r}")
                print("Resultado: REJEITADA")
                continue

            resultado = maquina.executar(
                cadeia,
                limite_passos=args.limite
            )

            # Exibe as configurações e o resultado.
            exibir_resultado(
                cadeia,
                resultado,
                rastreio=args.rastreio
            )

    except (ValueError, FileNotFoundError, TypeError) as erro:
        print(f"\nErro: {erro}")


if __name__ == "__main__":
    main()
