from dotenv import load_dotenv
from src.prompt import carregar_prompt
from src.entrada import entrada_usuario
from src.classificador import classificar_solicitacao

def main():
    # lê a chave API do arquivo .env
    load_dotenv()
    prompt = carregar_prompt()
    mensagem = entrada_usuario(prompt)
    
    resultado = classificar_solicitacao(mensagem)

    if resultado:
        print(resultado)

if __name__ == "__main__":
    main()