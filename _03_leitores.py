from _05_arquivos import salvar_leitores

# Cadastrar leitor
def cadastrar_leitor(leitores):
    print("\n===== CADASTRO DE LEITORES =====")

    codigo = input("Digite o código do leitor: ")

    for leitor in leitores:
        if leitor["codigo"] == codigo:
            print("Erro: Este código já está cadastrado!")
            return

    cpf = input("Digite o CPF do leitor: ")

    for leitor in leitores:
        if leitor["cpf"] == cpf:
            print("Erro: Este CPF já está cadastrado!")
            return

    nome = input("Digite o nome do leitor: ")
    telefone = input("Digite o telefone do leitor: ")
    email = input("Digite o e-mail do leitor: ")

    leitor = {
        "codigo": codigo,
        "cpf": cpf,
        "nome": nome,
        "telefone": telefone,
        "email": email
    }

    leitores.append(leitor)
    salvar_leitores(leitores)
    print("\nLeitor cadastrado com sucesso!")

# Consultar leitores
def listar_leitores(leitores):
    print("\n===== LEITORES CADASTRADOS =====")

    if len(leitores) == 0:
        print("Nenhum leitor foi cadastrado.")
        return

    for leitor in leitores:
        print("------------------------------")
        print(f"Código: {leitor['codigo']}")
        print(f"CPF: {leitor['cpf']}")
        print(f"Nome: {leitor['nome']}")
        print(f"Telefone: {leitor['telefone']}")
        print(f"E-mail: {leitor['email']}")

    print("------------------------------")

# Pesquisar leitor
def pesquisar_leitor(leitores):
    print("\n===== PESQUISAR LEITOR =====")

    busca = input("Digite o código ou nome do leitor: ").strip()

    encontrado = False

    for leitor in leitores:
        if (leitor["codigo"] == busca or busca.lower() in leitor["nome"].lower()):
            
            print("\n===== LEITOR ENCONTRADO =====")
            print(f"Código: {leitor['codigo']}")
            print(f"CPF: {leitor['cpf']}")
            print(f"Nome: {leitor['nome']}")
            print(f"Telefone: {leitor['telefone']}")
            print(f"E-mail: {leitor['email']}")

            encontrado = True

    if not encontrado:
        print("\nNenhum leitor encontrado.")
