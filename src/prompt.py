# importa o template do prompt
def carregar_prompt():
    with open('prompt.md', encoding='utf-8') as prompt:
        return prompt.read()