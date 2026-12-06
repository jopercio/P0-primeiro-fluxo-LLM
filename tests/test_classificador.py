import json
from unittest.mock import patch, MagicMock
from google.genai import errors
from src.classificador import classificar_solicitacao

def test_classificacao_sucesso():
    resposta_json = {
        "titulo": "Solicitação de férias",
        "categoria": "Recursos Humanos",
        "descricao": "Solicitação de período de férias.",
        "prioridade": "Média",
        "setor_responsavel": "Recursos Humanos",
        "informacoes_adicionais": None
    }

    resposta_simulada = MagicMock()
    resposta_simulada.text = json.dumps(resposta_json)

    with patch("src.classificador.genai.Client") as cliente_mock:
        cliente_mock.return_value.models.generate_content.return_value = resposta_simulada

        resultado = classificar_solicitacao("Preciso solicitar férias.")

    dados = json.loads(resultado)

    assert dados["categoria"] == "Recursos Humanos"
    assert dados["prioridade"] == "Média"

def test_classificacao_resposta_invalida(capsys):
    resposta_simulada = MagicMock()
    resposta_simulada.text = '{"categoria": "Contabilidade"}'

    with patch("src.classificador.genai.Client") as cliente_mock:
        cliente_mock.return_value.models.generate_content.return_value = resposta_simulada

        resultado = classificar_solicitacao("Preciso solicitar férias.")

    saida = capsys.readouterr()

    assert resultado is None
    assert "Erro na validação da resposta" in saida.out

def test_classificacao_erro_api(capsys):
    erro_api = errors.APIError(
        503,
        {"message": "Serviço temporariamente indisponível"}
    )

    with patch("src.classificador.genai.Client") as cliente_mock:
        cliente_mock.return_value.models.generate_content.side_effect = erro_api

        resultado = classificar_solicitacao("Preciso solicitar férias.")

    saida = capsys.readouterr()

    assert resultado is None
    assert "Erro na API do Gemini, código 503" in saida.out