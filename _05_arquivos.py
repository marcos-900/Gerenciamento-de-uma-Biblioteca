import json

# Salvar livros
def salvar_livros(livros):
    with open("_06_livros.json", "w", encoding="utf-8") as arquivo:
        json.dump(livros, arquivo, ensure_ascii=False, indent=4)

# Carregar livros
def carregar_livros():
    try:
        with open("_06_livros.json", "r", encoding="utf-8") as arquivo:
            return json.load(arquivo)
    except FileNotFoundError:
        return []

# Salvar leitores
def salvar_leitores(leitores):
    with open("_07_leitores.json", "w", encoding="utf-8") as arquivo:
        json.dump(leitores, arquivo, ensure_ascii=False, indent=4)

# Carregar leitores
def carregar_leitores():
    try:
        with open("_07_leitores.json", "r", encoding="utf-8") as arquivo:
            return json.load(arquivo)
    except FileNotFoundError:
        return []

# Salvar empréstimos
def salvar_emprestimos(emprestimos):
    with open("_08_emprestimos.json", "w", encoding="utf-8") as arquivo:
        json.dump(emprestimos, arquivo, ensure_ascii=False, indent=4)

# Carregar empréstimos
def carregar_emprestimos():
    try:
        with open("_08_emprestimos.json", "r", encoding="utf-8") as arquivo:
            return json.load(arquivo)
    except FileNotFoundError:
        return []
