
class Fita:
    """
    Representa a fita dinamicamente expansível de uma
    Máquina de Turing Determinística.
    """

    def __init__(self, entrada: str, branco: str = "_"):
        """
        Inicializa a fita com a palavra de entrada.

        Args:
            entrada: Palavra que será processada.
            branco: Símbolo utilizado para representar
                    as posições vazias da fita.
        """

        if not isinstance(entrada, str):
            raise TypeError("A entrada deve ser uma string.")

        if not isinstance(branco, str) or len(branco) != 1:
            raise ValueError("O símbolo branco deve ter um caractere.")

        self.branco = branco

        # Cada posição da fita é armazenada como uma chave.
        self.celulas = {
            posicao: simbolo
            for posicao, simbolo in enumerate(entrada)
        }

        # Mesmo uma entrada vazia possui uma posição inicial.
        if not entrada:
            self.celulas[0] = self.branco

    def ler(self, posicao: int) -> str:
        """
        Lê o símbolo de uma posição da fita.

        Caso a posição ainda não tenha sido inicializada,
        aloca automaticamente o símbolo branco.
        """

        return self.celulas.setdefault(posicao, self.branco)

    def escrever(self, posicao: int, simbolo: str) -> None:
        """
        Escreve um símbolo na posição indicada da fita.
        """

        if not isinstance(simbolo, str) or len(simbolo) != 1:
            raise ValueError("O símbolo deve ter exatamente um caractere.")

        self.celulas[posicao] = simbolo

    def obter_limites(self, cabeca: int) -> tuple[int, int]:
        """
        Retorna os limites mínimo e máximo da fita,
        considerando também a posição da cabeça.
        """

        inicio = min(min(self.celulas), cabeca)
        fim = max(max(self.celulas), cabeca)

        return inicio, fim

    def obter_conteudo(self, cabeca: int) -> list[str]:
        """
        Retorna os símbolos da fita em ordem,
        incluindo a posição atual da cabeça.
        """

        inicio, fim = self.obter_limites(cabeca)

        return [
            self.celulas.get(posicao, self.branco)
            for posicao in range(inicio, fim + 1)
        ]

    def obter_snapshot(self) -> dict[int, str]:
        """
        Retorna uma cópia do estado atual da fita.
        """

        return self.celulas.copy()
