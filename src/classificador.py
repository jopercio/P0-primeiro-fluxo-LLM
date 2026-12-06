
from google import genai
from google.genai import types, errors
from pydantic import ValidationError
from src.schemas import ValidaResposta


def classificar_solicitacao(mensagem: str) -> str | None:
    try:
        # inicializa o cliente
        client = genai.Client()

        config = types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=ValidaResposta,
            temperature=0.1
        )

        # chama o LLM
        resposta = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=mensagem,
            config=config
        )

        # valida a resposta
        dados_validados = ValidaResposta.model_validate_json(
            resposta.text
        )

        return dados_validados.model_dump_json(indent=2)

    except errors.APIError as error:
        print(f"Erro na API do Gemini, código {error.code}): {error.message}")

    except ValidationError as error:
        print(f"Erro na validação da resposta: {error}")

    except Exception as error:
        print(f"Erro ao processar solicitação: {error}")

    return None
