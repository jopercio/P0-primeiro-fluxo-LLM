# P0 - Primeiro Fluxo com LLM

## Sobre o projeto

Desenvolvimento de uma aplicação em Python que utiliza um modelo de linguagem (LLM), por meio de sua interface programática, para resolver um problema textual pequeno e real.

O projeto representa o primeiro ciclo de desenvolvimento de uma aplicação com Inteligência Artificial, abrangendo desde a identificação e delimitação de uma necessidade até a implementação, integração com um serviço externo, testes e documentação.

### Pergunta Motriz

Como fazer um modelo de linguagem resolver um problema real, do zero, sem depender de um tutorial passo a passo?

## Problema

Uma pessoa que recebe solicitações precisa transformar mensagens informais em registros padronizados, porque atualmente enfrenta dificuldades para organizar e encaminhar as demandas.

## Solução proposta

### Classificador de solicitações e ocorrências

A aplicação utiliza um modelo de linguagem para interpretar mensagens informais, identificar informações relevantes e organizá-las em campos previamente definidos, produzindo uma resposta estruturada em JSON.

### Fluxo de funcionamento

1. **Entrada textual:** o usuário fornece uma solicitação.
2. **Validação da entrada:** a aplicação verifica se o texto foi preenchido corretamente.
3. **Processamento pelo LLM:** a mensagem é enviada à API do Gemini para interpretação e classificação.
4. **Validação da resposta:** os dados retornados são validados com Pydantic, conforme um esquema predefinido.
5. **Resultado:** as informações estruturadas são exibidas ao usuário.

### Por que utilizar um LLM?

Pessoas podem descrever uma mesma situação de maneiras diferentes. O modelo permite interpretar o contexto e a intenção da mensagem, identificando as informações necessárias para sua classificação e organização.

## Estrutura da resposta

A aplicação organiza as solicitações nos seguintes campos:

| Campo | Descrição |
|---|---|
| `titulo` | Descrição curta e objetiva da solicitação |
| `categoria` | Área à qual a solicitação pertence |
| `descricao` | Resumo do que foi solicitado ou relatado |
| `prioridade` | Baixa, Média ou Alta |
| `setor_responsavel` | Área responsável pelo encaminhamento |
| `informacoes_adicionais` | Detalhes relevantes, quando disponíveis |

As categorias disponíveis são: Recursos Humanos, Financeiro, Infraestrutura, Tecnologia da Informação, Administrativo, Compras e Suprimentos, Atendimento e Outros.

## Tecnologias utilizadas

- **Python:** linguagem de programação.
- **Google Gemini API:** integração com o modelo de linguagem.
- **Google Gen AI SDK:** comunicação programática com a API.
- **Pydantic:** validação e estruturação dos dados retornados.
- **python-dotenv:** carregamento de variáveis de ambiente.
- **pytest:** execução dos testes automatizados.

## Estrutura do projeto

```text
P0-Primeiro-Fluxo-com-LLM/
├── main.py
├── prompt.md
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
├── src/
│   ├── __init__.py
│   ├── prompt.py
│   ├── entrada.py
│   ├── classificador.py
│   └── schemas.py
└── tests/
    ├── __init__.py
    ├── test_entrada.py
    ├── test_schemas.py
    └── test_classificador.py
```

## Instalação e configuração

### 1. Clonar o repositório

```bash
git clone https://github.com/jopercio/P0-primeiro-fluxo-LLM.git
cd P0-Primeiro-Fluxo-com-LLM
```

### 2. Criar um ambiente virtual

```bash
python -m venv .venv
```

Ativar o ambiente:

**Windows:**
```bash
.venv\Scripts\activate
```

**Linux/macOS:**
```bash
source .venv/bin/activate
```

### 3. Instalar as dependências

```bash
pip install -r requirements.txt
```

### 4. Configurar a chave da API

A aplicação utiliza a API do Google Gemini para processar as solicitações. Para executá-la, é necessário obter uma chave de API no [Google AI Studio](https://aistudio.google.com/).

Crie um arquivo `.env` na raiz do projeto, seguindo o modelo disponibilizado em `.env.example`.

Substitua pela chave obtida no Google AI Studio.

**Importante:** o arquivo `.env` contém informações privadas e não deve ser compartilhado.

## Execução da aplicação

Com o ambiente virtual ativado e a chave da API configurada, execute:

```bash
python main.py
```

Digite uma solicitação quando solicitado pelo programa. A aplicação processará a mensagem e exibirá o resultado estruturado em JSON.

### Exemplo de entrada

```text
Faz duas semanas que solicitei minhas férias e ainda não tive retorno. Preciso de uma resposta porque pretendo viajar no próximo mês.
```

### Exemplo de saída

```json
{
  "titulo": "Atraso no retorno da solicitação de férias",
  "categoria": "Recursos Humanos",
  "descricao": "O colaborador solicitou férias há duas semanas e ainda não obteve retorno, necessitando de uma resposta para planejar viagem no próximo mês.",
  "prioridade": "Média",
  "setor_responsavel": "Recursos Humanos",
  "informacoes_adicionais": "Prazo da solicitação: duas semanas atrás. Motivo da urgência: viagem planejada para o próximo mês."
}
```

## Testes automatizados

O projeto utiliza pytest para verificar o comportamento dos principais componentes da aplicação.

Os testes contemplam:

- Validação de entradas vazias ou inválidas.
- Aceitação de entradas válidas.
- Validação dos campos e valores permitidos pelo esquema Pydantic.
- Simulação de respostas válidas e inválidas do modelo.
- Tratamento de erros da API e de exceções inesperadas.

Para executar os testes:

```bash
pytest -v
```

## Evolução do projeto

- [x] Básico
- [x] Intermediário
- [x] Avançado