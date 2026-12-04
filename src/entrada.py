import re

"""
Função para receber a entrada do usuário.
Valida se está vazia ou sem letras. Se estiver, continua
até o usuário digitar um entrada válida. Se passou, monta a mensagem.
"""
def entrada_usuario(prompt):
    while True:
        entrada=input("Digite sua solicitação: ").strip()
        if not entrada or not re.search(r'[a-zA-ZÀ-ÿ]', entrada):
            print("Solicitação inválida. Tente novamente.")
            continue

        mensagem = f"""
        {prompt}                                   
        Solicitação do usuário:
        {entrada}
        """
        return mensagem