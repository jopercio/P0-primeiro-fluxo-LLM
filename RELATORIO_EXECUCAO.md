# Relatório de Execução — P0: Primeiro Fluxo com LLM

## 1. Identificação

**Projeto:** Classificador de solicitações e ocorrências  
**Linguagem:** Python 3.13  
**LLM:** Gemini 3.5 Flash Lite  
**Serviço:** Google Gemini API

## 2. Evolução por nível

| Nível | Implementação |
|---|---|
| Básico | Implementação do fluxo funcional: recebimento de uma solicitação do usuário, preparação do prompt, chamada à API do Gemini e apresentação da resposta. |
| Intermediário | Organização do código em módulos, validação da entrada e implementação de tratamento de erros durante a comunicação com o serviço. |
| Avançado | Validação da resposta estruturada com Pydantic, testes automatizados com pytest e organização das dependências para permitir a reprodução da aplicação em outro ambiente. |

## 3. Decisões principais

| Decisão | Alternativa considerada | Justificativa |
|---|---|---|
| Utilizar o Gemini como modelo de linguagem. | Utilizar outro serviço de LLM. | Permitiu integrar um modelo por meio de uma API e realizar a classificação de mensagens em linguagem natural. |
| Definir uma estrutura de resposta com Pydantic. | Trabalhar diretamente com o texto retornado pelo modelo. | Permite validar os campos, os tipos e os valores esperados antes de apresentar o resultado. |
| Utilizar variáveis de ambiente para a credencial. | Informar a chave diretamente no código. | Evita expor a chave de acesso no repositório e facilita a configuração em outros ambientes. |
| Utilizar pytest e mocks nos testes automatizados. | Depender de chamadas reais à API. | Permite testar diferentes cenários de sucesso e falha sem depender da disponibilidade do serviço externo. |

## 4. Testes e resultados

Foram realizados testes automatizados com pytest, utilizando mocks para simular respostas do modelo e erros da API.

| Teste | Entrada ou situação | Resultado esperado | Resultado obtido |
|---|---|---|---|
| Entrada válida | Solicitação contendo texto | Aceitar e preparar a mensagem | Aprovado |
| Entrada vazia | Texto vazio | Solicitar nova entrada | Aprovado |
| Entrada sem letras | Texto contendo apenas números ou símbolos | Rejeitar a entrada | Aprovado |
| Resposta válida | JSON compatível com o esquema | Validar e retornar os dados | Aprovado |
| Categoria inválida | Categoria fora das opções permitidas | Rejeitar a resposta | Aprovado |
| Prioridade inválida | Prioridade fora das opções permitidas | Rejeitar a resposta | Aprovado |
| Campos opcionais | Campos opcionais com valor nulo | Aceitar os valores | Aprovado |
| Classificação bem-sucedida | Resposta simulada válida do modelo | Retornar os dados estruturados | Aprovado |
| Resposta inválida | Conteúdo incompatível com o esquema | Tratar o erro de validação | Aprovado |
| Erro da API | Simulação de erro HTTP 503 | Capturar e informar o erro | Aprovado |

**Resultado geral:** 10 testes automatizados aprovados.

Também foi realizada uma execução real da aplicação, com chamada à API do Gemini. A mensagem de solicitação de férias foi processada e o modelo retornou um JSON válido, contendo os campos necessários.

A instalação das dependências e a execução dos testes também foram verificadas em um ambiente virtual.

## 5. Falhas e limitações

**Limitações conhecidas:**

- A classificação depende da disponibilidade da API do Gemini e de uma conexão com a internet.
- A interpretação e a classificação são geradas por um modelo de linguagem, podendo apresentar resultados diferentes para mensagens semelhantes.
- A aplicação não possui persistência de solicitações nem interface gráfica, sendo os resultados apresentados diretamente no terminal.

## 6. Uso de IA no desenvolvimento

**Ferramenta utilizada:** ChatGPT.

A ferramenta foi utilizada como apoio durante o desenvolvimento, nas seguintes atividades:

| Tarefa | Resultado aproveitado | Verificação realizada |
|---|---|---|
| Organização do código e separação de responsabilidades | Sugestões para modularização da aplicação | Revisão do código e execução da aplicação |
| Sugestões para tratamento de erros | Orientações para validação de entradas, respostas e exceções | Execução de testes automatizados |
| Revisão dos testes | Sugestões de cenários de sucesso e falha e uso de mocks | Execução do pytest e aprovação dos 10 testes |
| Documentação | Apoio na elaboração do README e do relatório de execução| Conferência com os arquivos e resultados reais do projeto |

As sugestões foram analisadas e adaptadas durante o desenvolvimento.

## 7. Reflexão final

O principal aprendizado foi compreender o fluxo de desenvolvimento de uma aplicação que integra um modelo de linguagem a um programa Python, desde a formulação do problema até a validação e apresentação da resposta.

A competência mais desenvolvida foi a integração de serviços de IA por API, associada à organização do código e à criação de testes automatizados.

Como próximo passo de aprimoramento, pretende-se aprofundar a avaliação da qualidade das classificações produzidas pelo modelo, considerando diferentes mensagens e situações em que a interpretação pode ser ambígua.

## 8. Vídeo de demonstração

**Link:** [https://youtu.be/mBVljfY3Weo]
