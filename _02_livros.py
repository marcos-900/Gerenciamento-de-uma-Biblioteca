from _05_arquivos import salvar_livros

# Cadastrar livro
def cadastrar_livro(livros):
    print("\n===== CADASTRO DE LIVROS =====")

    codigo = input("Digite o código do livro: ")

    for livro in livros:
        if livro["codigo"] == codigo:
            print("Erro: Este código já está cadastrado!")
            return

    titulo = input("Digite o título do livro: ")
    autor = input("Digite o nome do autor: ")
    editora = input("Digite o nome da editora: ")

    ano = int(input("Digite o ano de publicação: "))
    quantidade = int(input("Digite a quantidade de exemplares: "))

    livro = {
        "codigo": codigo,
        "titulo": titulo,
        "autor": autor,
        "editora": editora,
        "ano": ano,
        "quantidade": quantidade
    }

    livros.append(livro)

    salvar_livros(livros)

    print("\nLivro cadastrado com sucesso!")

# Consultar livros
def consultar_livros(livros):
    print("\n===== LIVROS CADASTRADOS =====")

    if len(livros) == 0:
        print("Nenhum livro foi cadastrado.")
        return

    for livro in livros:
        print("-------------------------")
        print("Código:", livro["codigo"])
        print("Título:", livro["titulo"])
        print("Autor:", livro["autor"])
        print("Editora:", livro["editora"])
        print("Ano de publicação:", livro["ano"])
        print("Quantidade:", livro["quantidade"])

# Pesquisar livro
def pesquisar_livro(livros):
    print("\n===== PESQUISAR LIVRO =====")

    pesquisa = input("Digite o código ou título do livro: ").strip()

    encontrado = False

    for livro in livros:
        if (pesquisa.lower() == livro["codigo"].lower() or pesquisa.lower() in livro["titulo"].lower()):
            
            print("\n===== LIVRO ENCONTRADO =====")
            print("Código:", livro["codigo"])
            print("Título:", livro["titulo"])
            print("Autor:", livro["autor"])
            print("Editora:", livro["editora"])
            print("Ano:", livro["ano"])
            print("Quantidade:", livro["quantidade"])

            encontrado = True

    if not encontrado:
        print("\nNenhum livro encontrado.")

# Atualizar livro
def atualizar_livro(livros):
    print("\n===== ATUALIZAR LIVRO =====")

    codigo = input("Digite o código do livro: ")

    for livro in livros:
        if livro["codigo"] == codigo:

            print("\nLivro encontrado!")
            print("Título:", livro["titulo"])

            novo_titulo = input("Novo título (Enter para manter): ")

            novo_autor = input("Novo autor (Enter para manter): ")

            nova_editora = input("Nova editora (Enter para manter): ")

            novo_ano = input("Novo ano (Enter para manter): ")

            nova_quantidade = input("Nova quantidade (Enter para manter): ")

            if novo_titulo != "":
                livro["titulo"] = novo_titulo

            if novo_autor != "":
                livro["autor"] = novo_autor

            if nova_editora != "":
                livro["editora"] = nova_editora

            if novo_ano != "":
                livro["ano"] = int(novo_ano)

            if nova_quantidade != "":
                livro["quantidade"] = int(nova_quantidade)

            salvar_livros(livros)

            print("\nLivro atualizado com sucesso!")
            return

    print("Livro não encontrado.")

# Excluir livro
def excluir_livro(livros):
    print("\n===== EXCLUIR LIVRO =====")

    codigo = input("Digite o código do livro: ")

    for livro in livros:
        if livro["codigo"] == codigo:

            print("\nLivro encontrado!")
            print("Título:", livro["titulo"])

            confirmacao = input("Deseja realmente excluir este livro? (s/n): ")

            if confirmacao.lower() == "s":
                livros.remove(livro)

                salvar_livros(livros)

                print("\nLivro excluído com sucesso!")
            else:
                print("\nExclusão cancelada.")

            return

    print("Livro não encontrado.")

print("Arquivo livros.py foi carregado!")
print("Funções disponíveis:", dir())