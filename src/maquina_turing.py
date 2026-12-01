
from src.fita import Fita


class MaquinaTuring:
    """
    Representa uma Máquina de Turing Determinística.
    """

    def __init__(
        self,
        estados,
        alfabeto_entrada,
        alfabeto_fita,
        estado_inicial,
        estados_finais,
        transicoes
    ):
        self.estados = estados
        self.alfabeto_entrada = alfabeto_entrada
        self.alfabeto_fita = alfabeto_fita
        self.estado_inicial = estado_inicial
        self.estados_finais = estados_finais
        self.transicoes = transicoes

    def executar(self, entrada, limite_passos=10000):
        """
        Executa a máquina sobre uma palavra e retorna
        o resultado e o histórico da computação.
        """

        if not isinstance(entrada, str):
            raise TypeError("A entrada deve ser uma string.")

        if not isinstance(limite_passos, int) or limite_passos < 0:
            raise ValueError("O limite de passos deve ser um inteiro não negativo.")

        # Inicializa a fita, a cabeça e o estado.
        fita = Fita(entrada)
        cabeca = 0
        estado_atual = self.estado_inicial
        passos = 0

        # Guarda todas as configurações da máquina.
        historico = [{
            "estado": estado_atual,
            "cabeca": cabeca,
            "fita": fita.obter_snapshot(),
            "transicao": None
        }]

        while True:

            # Verifica se a máquina chegou a um estado final.
            if estado_atual in self.estados_finais:
                return {
                    "resultado": "ACEITA",
                    "passos": passos,
                    "historico": historico
                }

            # Impede que a máquina execute indefinidamente.
            if passos >= limite_passos:
                return {
                    "resultado": "LIMITE",
                    "passos": passos,
                    "historico": historico
                }

            # Lê o símbolo que está na posição da cabeça.
            simbolo_lido = fita.ler(cabeca)

            # Procura a transição correspondente.
            chave = (estado_atual, simbolo_lido)

            if chave not in self.transicoes:
                return {
                    "resultado": "REJEITADA",
                    "passos": passos,
                    "historico": historico
                }

            proximo_estado, simbolo_escrito, direcao = self.transicoes[chave]

            # Escreve o novo símbolo na fita.
            fita.escrever(cabeca, simbolo_escrito)

            # Movimenta a cabeça para a direção indicada.
            if direcao == "D":
                cabeca += 1
            elif direcao == "E":
                cabeca -= 1
            else:
                raise ValueError("Direção inválida. Utilize E ou D.")

            # Atualiza o estado da máquina.
            estado_atual = proximo_estado
            passos += 1

            # Guarda a configuração após a transição.
            historico.append({
                "estado": estado_atual,
                "cabeca": cabeca,
                "fita": fita.obter_snapshot(),
                "transicao": {
                    "estado_atual": chave[0],
                    "simbolo_lido": simbolo_lido,
                    "proximo_estado": proximo_estado,
                    "simbolo_escrito": simbolo_escrito,
                    "direcao": direcao
                }
            })
