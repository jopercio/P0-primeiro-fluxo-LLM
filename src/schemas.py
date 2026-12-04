from pydantic import BaseModel, Field
from typing import Optional, Literal

# validação do esquema JSON da resposta
class ValidaResposta(BaseModel):
    titulo: Optional[str] = Field(
        default=None,
        description="Descrição curta e objetiva da solicitação."
    )

    categoria: Literal[
        "Recursos Humanos",
        "Financeiro",
        "Infraestrutura",
        "Tecnologia da Informação",
        "Administrativo",
        "Compras e Suprimentos",
        "Atendimento",
        "Outros"
    ]

    descricao: Optional[str] = Field(
        default=None,
        description="Resumo claro do que foi solicitado ou relatado."
    )

    prioridade: Literal["Baixa", "Média", "Alta"]
    
    setor_responsavel: str = Field(description="Área que deverá receber a solicitação, considerando seu conteúdo.")
    
    informacoes_adicionais: Optional[str] = Field(
        default=None,
        description="Detalhes relevantes ou null."
    )