from google import genai
from google.genai import types
from src.schemas import ValidaResposta

def classificar_solicitacao(mensagem: str) -> str | None:
    # inicializa o cliente
    client = genai.Client()

    config = types.GenerateContentConfig(
        response_mime_type="application/json",
        response_schema=ValidaResposta,
        temperature=0.1
    )
    try: 
        # chamar o LLM
        resposta = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=mensagem,
            config=config
        )
        dados_validados = ValidaResposta.model_validate_json(resposta.text)
        return dados_validados.model_dump_json(indent=2)
    
    except Exception as error:
        print(f"Erro ao processar solicitação: {error}")
        return None
