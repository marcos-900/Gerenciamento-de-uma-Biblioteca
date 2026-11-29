# Importar funções de livros.py
from _02_livros import (cadastrar_livro, consultar_livros, pesquisar_livro, atualizar_livro, excluir_livro)

# Importar funções de leitores.py
from _03_leitores import (cadastrar_leitor, listar_leitores, pesquisar_leitor)

# Importar funções de emprestimos.py
from _04_emprestimos import(registrar_emprestimo, registrar_devolucao, consultar_emprestimos)

# Importar funções de arquivos.py
from _05_arquivos import (carregar_livros, carregar_leitores, carregar_emprestimos)

# Menu principal
def menu():
    print("\n===== SISTEMA DE GERENCIAMENTO DE BIBLIOTECA =====")
    print("[1] - Cadastrar livro")
    print("[2] - Consultar livros")
    print("[3] - Pesquisar livro")
    print("[4] - Cadastrar leitor")
    print("[5] - Consultar leitores")
    print("[6] - Pesquisar leitor")
    print("[7] - Registrar empréstimo")
    print("[8] - Registrar devolução")
    print("[9] - Consultar empréstimos")
    print("[10] - Atualizar livro")
    print("[11] - Excluir livro")
    print("[0] - Sair")

# Programa principal
def main():

    livros = carregar_livros()
    leitores = carregar_leitores()
    emprestimos = carregar_emprestimos()

    while True:

        menu()

        opcao = input("\nEscolha uma opção: ")

        if opcao == "1":
            cadastrar_livro(livros)

        elif opcao == "2":
            consultar_livros(livros)

        elif opcao == "3":
            pesquisar_livro(livros)

        elif opcao == "4":
            cadastrar_leitor(leitores)

        elif opcao == "5":
            listar_leitores(leitores)

        elif opcao == "6":
            pesquisar_leitor(leitores)

        elif opcao == "7":
            registrar_emprestimo(livros, leitores, emprestimos)

        elif opcao == "8":
            registrar_devolucao(livros, emprestimos)

        elif opcao == "9":
            consultar_emprestimos(livros, leitores, emprestimos)

        elif opcao == "10":
            atualizar_livro(livros)

        elif opcao == "11":
            excluir_livro(livros)

        elif opcao == "0":
            print("Sistema encerrado!")
            break

        else:
            print("Opção inválida!")

if __name__ == "__main__":
    
    main()