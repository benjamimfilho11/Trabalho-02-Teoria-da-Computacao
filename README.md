
# Simulador de Máquina de Turing

Trabalho 02 - Teoria da Computação
Universidade Federal do Piauí (UFPI)

# Alunos

Benjamim Pessoa Vale Filho
Gustavo Bastos Ribeiro Carvalho
João Vinicio Rosal

## 1. Descrição do projeto

Este projeto implementa um simulador de Máquina de Turing Determinística utilizando Python.

O programa carrega a definição formal de uma máquina a partir de um arquivo JSON e executa uma lista de cadeias de teste, apresentando o processo de computação passo a passo.

O simulador permite visualizar as Configurações Instantâneas (CI), acompanhar as transições realizadas e identificar se uma cadeia foi aceita, rejeitada ou se atingiu o limite de execução.

## 2. Tecnologias e dependências

- Python 3.13
- JSON (biblioteca nativa do Python)
- Argparse (biblioteca nativa do Python)
- Pytest (utilizado nos testes automatizados)

Não são utilizadas bibliotecas especializadas de Teoria da Computação ou Autômatos.

## 3. Como executar o programa

Primeiramente, instale o Python.

Na raiz do projeto, execute o simulador informando o arquivo JSON:

```bash
py main.py exemplos/exemplo_professor.json
```

Para ativar o modo de rastreio:

```bash
py main.py exemplos/exemplo_professor.json --rastreio
```

Para definir um limite de transições:

```bash
py main.py exemplos/exemplo_professor.json --limite 500
```

Também é possível combinar as opções:

```bash
py main.py exemplos/exemplo_professor.json --rastreio --limite 500
```

## 4. Forma de interação

A interação acontece pelo terminal.

O usuário informa o caminho do arquivo JSON que contém a definição formal da Máquina de Turing.

O arquivo apresenta:

- Conjunto de estados;
- Alfabeto de entrada;
- Alfabeto da fita;
- Estado inicial;
- Estados finais;
- Função de transição;
- Lista de cadeias para teste.

O programa carrega e valida essas informações, executando cada cadeia individualmente.

Durante a execução, são apresentados:

- Estado atual;
- Conteúdo da fita;
- Posição da cabeça de leitura e escrita;
- Número do passo;
- Transições realizadas, quando o modo de rastreio está ativado;
- Resultado final da computação.

O símbolo branco utilizado na fita é representado por `_`.

Os resultados possíveis são ACEITA, REJEITADA e LIMITE.

## 5. Organização do código

### Diretório src/

- fita.py: controla a fita dinamicamente expansível, permitindo leitura, escrita e acesso a posições negativas e positivas.
- maquina_turing.py: executa a computação, controla os estados, consulta as transições e movimenta a cabeça.
- validador.py: verifica a consistência da definição formal da máquina.
- leitor.py: carrega os arquivos JSON e converte as transições para o formato utilizado pelo simulador.
- visualizador.py: apresenta as Configurações Instantâneas e o modo de rastreio.

### Diretório exemplos/

Contém arquivos JSON com diferentes definições de Máquinas de Turing para demonstrar o funcionamento do simulador.

### Diretório tests/

Contém os testes automatizados dos módulos, desenvolvidos com Pytest.

### Arquivo main.py

Integra os módulos e permite executar o simulador pelo terminal.

## 6. Executar os testes

Para executar todos os testes automatizados, utilize:

```bash
py -m pytest -v
```

Para executar os testes de um módulo específico:

```bash
py -m pytest tests/test_fita.py -v
```

## 7. Estrutura do projeto

```text
Trabalho-02-Teoria-da-Computacao/
│
├── exemplos/
│   ├── exemplo_professor.json
│   ├── anbn.json
│   ├── palindromos.json
│   ├── incremento_binario.json
│   └── loop_infinito.json
│
├── src/
│   ├── __init__.py
│   ├── fita.py
│   ├── maquina_turing.py
│   ├── leitor.py
│   ├── validador.py
│   └── visualizador.py
│
├── tests/
│   ├── __init__.py
│   ├── test_fita.py
│   ├── test_maquina_turing.py
│   ├── test_validador.py
│   ├── test_leitor.py
│   └── test_visualizador.py
│
├── main.py
├── requirements-dev.txt
├── README.md
└── .gitignore
```
