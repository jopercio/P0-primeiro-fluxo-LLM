from src.entrada import entrada_usuario

def test_entrada_valida(monkeypatch):
    monkeypatch.setattr(
        "builtins.input",
        lambda __: "Preciso solicitar férias"
    )

    resultado = entrada_usuario("Classifique a solicitação")
    assert "Preciso solicitar férias" in resultado
    assert "Classifique a solicitação" in resultado

def test_entrada_vazia(monkeypatch, capsys):
    entradas = iter(["", "Preciso solicitar férias"])

    monkeypatch.setattr(
        "builtins.input",
        lambda _: next(entradas)
    )

    resultado = entrada_usuario("Classifique a solicitação")

    saida = capsys.readouterr()

    assert "Solicitação inválida" in saida.out
    assert "Preciso solicitar férias" in resultado


def test_entrada_sem_letras(monkeypatch, capsys):
    entradas = iter(["12345!!!", "Preciso solicitar férias"])

    monkeypatch.setattr(
        "builtins.input",
        lambda _: next(entradas)
    )

    resultado = entrada_usuario("Classifique a solicitação")

    saida = capsys.readouterr()

    assert "Solicitação inválida" in saida.out
    assert "Preciso solicitar férias" in resultado   