from datetime import date
from _05_arquivos import salvar_emprestimos, salvar_livros

# Registrar empréstimo
def registrar_emprestimo(livros, leitores, emprestimos):
    print("\n===== REGISTRAR EMPRÉSTIMO =====")

    codigo_leitor = input("Digite o código do leitor: ")

    leitor_encontrado = None

    for leitor in leitores:
        if str(leitor["codigo"]).strip() == codigo_leitor:
            leitor_encontrado = leitor
            break

    if leitor_encontrado is None:
        print("Erro: Leitor não cadastrado!")
        return

    codigo_livro = input("Digite o código do livro: ")

    livro_encontrado = None

    for livro in livros:
        if str(livro["codigo"]).strip() == codigo_livro:
            livro_encontrado = livro
            break

    if livro_encontrado is None:
        print("Erro: Livro não cadastrado!")
        return

    quantidade = int(livro_encontrado.get("quantidade", 0))

    if quantidade <= 0:
        print("Erro: Não existem exemplares disponíveis!")
        return

    codigo_emprestimo = str(
        len(emprestimos) + 1
    ).zfill(3)

    data_emprestimo = date.today().strftime("%d/%m/%Y")

    emprestimo = {
        "codigo": codigo_emprestimo,
        "codigo_leitor": codigo_leitor,
        "codigo_livro": codigo_livro,
        "data_emprestimo": data_emprestimo,
        "status": "Em andamento"
    }

    emprestimos.append(emprestimo)

    livro_encontrado["quantidade"] -= 1

    salvar_emprestimos(emprestimos)
    salvar_livros(livros)

    print("\nEmpréstimo registrado com sucesso!")
    print(f"Código: {codigo_emprestimo}")
    print(f"Leitor: {leitor_encontrado['nome']}")
    print(f"Livro: {livro_encontrado['titulo']}")
    print(f"Data: {data_emprestimo}")

# Registrar devolução
def registrar_devolucao(livros, emprestimos):
    print("\n===== REGISTRAR DEVOLUÇÃO =====")

    codigo_livro = input("Digite o código do livro: ")
    codigo_leitor = input("Digite o código do leitor: ")

    emprestimo_encontrado = None

    for emprestimo in emprestimos:
        if (
            emprestimo["codigo_livro"] == codigo_livro
            and emprestimo["codigo_leitor"] == codigo_leitor
            and emprestimo["status"] == "Em andamento"
        ):
            emprestimo_encontrado = emprestimo
            break

    if emprestimo_encontrado is None:
        print("Empréstimo não encontrado ou já devolvido!")
        return

    livro_encontrado = None

    for livro in livros:
        if livro["codigo"] == codigo_livro:
            livro_encontrado = livro
            break

    if livro_encontrado is None:
        print("Livro não encontrado no cadastro!")
        return

    emprestimo_encontrado["status"] = "Devolvido"

    emprestimo_encontrado["data_devolucao"] = (
        date.today().strftime("%d/%m/%Y")
    )

    livro_encontrado["quantidade"] += 1

    salvar_emprestimos(emprestimos)
    salvar_livros(livros)

    print("\nDevolução registrada com sucesso!")
    print("Livro devolvido ao estoque.")

# Consultar empréstimos
def consultar_emprestimos(livros, leitores, emprestimos):
    print("\n===== CONSULTAR EMPRÉSTIMOS =====")

    if len(emprestimos) == 0:
        print("Nenhum empréstimo foi registrado.")
        return

    for emprestimo in emprestimos:

        codigo_livro = emprestimo["codigo_livro"]
        codigo_leitor = emprestimo["codigo_leitor"]

        livro_encontrado = None

        for livro in livros:
            if livro["codigo"] == codigo_livro:
                livro_encontrado = livro
                break

        leitor_encontrado = None

        for leitor in leitores:
            if leitor["codigo"] == codigo_leitor:
                leitor_encontrado = leitor
                break

        print("\n------------------------------")

        print(f"Código do empréstimo: {emprestimo['codigo']}")
        print(f"Código do livro: {codigo_livro}")

        if livro_encontrado:
            print(f"Título: {livro_encontrado['titulo']}")
        else:
            print("Título: Livro não encontrado")

        print(f"Código do leitor: {codigo_leitor}")

        if leitor_encontrado:
            print(f"Nome do leitor: {leitor_encontrado['nome']}")
        else:
            print("Nome do leitor: Leitor não encontrado")

        print(f"Data do empréstimo: {emprestimo['data_emprestimo']}")

        if "data_devolucao" in emprestimo:
            print(f"Data da devolução: {emprestimo['data_devolucao']}")
            
        else:
            print("Data da devolução: Ainda não devolvido")

        print(f"Status: {emprestimo['status']}")

    print("\n------------------------------")
