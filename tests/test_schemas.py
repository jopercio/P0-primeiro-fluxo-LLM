import pytest
from pydantic import ValidationError
from src.schemas import ValidaResposta


def test_resposta_valida():
    dados = {
        "titulo": "Solicitação de férias",
        "categoria": "Recursos Humanos",
        "descricao": "Solicitação de período de férias.",
        "prioridade": "Média",
        "setor_responsavel": "Recursos Humanos",
        "informacoes_adicionais": None
    }

    resposta = ValidaResposta(**dados)

    assert resposta.categoria == "Recursos Humanos"
    assert resposta.prioridade == "Média"


def test_categoria_invalida():
    dados = {
        "titulo": "Solicitação de férias",
        "categoria": "Contabilidade",
        "descricao": "Solicitação de período de férias.",
        "prioridade": "Média",
        "setor_responsavel": "Recursos Humanos",
        "informacoes_adicionais": None
    }

    with pytest.raises(ValidationError):
        ValidaResposta(**dados)


def test_prioridade_invalida():
    dados = {
        "titulo": "Solicitação de férias",
        "categoria": "Recursos Humanos",
        "descricao": "Solicitação de período de férias.",
        "prioridade": "Urgente",
        "setor_responsavel": "Recursos Humanos",
        "informacoes_adicionais": None
    }

    with pytest.raises(ValidationError):
        ValidaResposta(**dados)


def test_campos_opcionais_aceitam_none():
    dados = {
        "titulo": None,
        "categoria": "Outros",
        "descricao": None,
        "prioridade": "Baixa",
        "setor_responsavel": "Não identificado",
        "informacoes_adicionais": None
    }

    resposta = ValidaResposta(**dados)

    assert resposta.titulo is None
    assert resposta.descricao is None
    assert resposta.informacoes_adicionais is None