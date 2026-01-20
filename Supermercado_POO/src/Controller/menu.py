# importacao
from Model.tabelas import *
from Service.classe import *
import os

# limpar tela
limpar = lambda:os.system("cls" if os.name == "nt" else "clear")

# tratar erros
try:

    # função de menu do admin
    def admin(Usuario):
        # loop
        while True:
            # try e except
            try:
                # limpar
                limpar()

                #menu
                print(f"{30*"-"}Admin{30*"-"}")
                print(f"1 - Excluir usuario")
                print(f"2 - Alterar usuario")
                print(f'3 - Listar usuarios')
                print(f'4 - Deletar produtos')
                print(f"5 - Voltar")

                # usuario escolhe
                escolha = int(input(f"Escolha uma opção: ").strip())
                
                # possiveis escolhas
                match escolha:
                    # caso excluir usuario
                    case 1:
                        # limpar
                        limpar()

                        # titulo
                        print(f"{30*"-"}Excluir usuario{30*"-"}")

                        # funcao para listar os usuarios
                        Usuarioss.listar_usuario(Usuarioss)

                        # usuario digita
                        Usuario.ide = str(input(f"Digite o id do usuario que deseja excluir: ").strip())

                        # funcao para excluir o usuario
                        Usuarioss.excluir_usuario(Usuario)

                    # caso altere usuario
                    case 2:
                        # limpar
                        limpar()

                        # titulo
                        print(f"{30*"-"}Alterar usuario{30*"-"}")

                        # funcao para listar os usuario
                        Usuarioss.listar_usuario(Usuarioss)

                        # usuario digita
                        Usuario.ide = str(input(f"Digite o id do usuario que deseja excluir: ").strip())
                        Usuario.nome = str(input(f"Digite o novo nome do usuario: ").strip().title())
                        Usuario.email = str(input(f"Digite o novo email do usuario: ").strip().title())
                        Usuario.senha = str(input(f"Digite o nova senha do usuario: ").strip())

                        # funcao para alterar usuario
                        Usuarioss.alterar_usuario(Usuario)

                    # caso listar usuario
                    case 3:
                        # limpar
                        limpar()

                        # titulo
                        print(f"{30*"-"}Listar usuario{30*"-"}")

                        # funcao para listar
                        Usuarioss.listar_usuario(Usuarioss)

                    # caso excluir produto
                    case 4:
                        # limpar
                        limpar()

                        # titulo
                        print(f"{30*"-"}Deletar produto{30*"-"}")

                        # funcao para excluir produto
                        Estoque.excluir_item(Usuarioss)

                    # caso sair
                    case 5:
                        print(f"Saindo do sistema...")
                        break

            # tratar erros
            except Exception as e:
                print(f"ERROR: {e}")
                input(f"Pressione ENTER para continuar")

    # função de menu
    def menu_principal(Usuario):
        # loop
        while True:
                # limpar
                limpar()

                #menu
                print(f"{30*"-"}Mercado{30*"-"}")
                print(f"1 - Cadastrar produto")
                print(f"2 - Listar produtos")
                print(f"3 - Editar produtos")
                print(f"4 - Vender produtos")
                print(f"5 - Sair")

                # usuario escolhe
                escolha = int(input(f"Escolha uma opção: ").strip())

                # escolhas do usuario
                match escolha:
                    # caso cadastrar
                    case 1:
                        # limpar
                        limpar()

                        # titulo
                        print(f"{30*"-"}Cadastrar produto{30*"-"}")

                        # usuario digita
                        Item.nome = str(input(f"Digite o nome do produto: ").strip().title())
                        Item.preco = float(input(f"Digite o preco do produto: ").replace(",",".").strip())
                        Item.quanti = int(input(f"Digite a quantidade de produto: ").strip())

                        # funcao para cadastrar itens
                        Estoque.cadastrar_item(Item)

                    # caso listar
                    case 2:
                        # limpar
                        limpar()

                        # funcao para listar itens
                        Estoque.listar_item(Estoque)

                    # caso editar produto
                    case 3:
                        # limpar
                        limpar()

                        # titulo
                        print(f"{30*"-"}Editar produto{30*"-"}")

                        # funcao para listar
                        Estoque.listar_item(Estoque)
                        print(f"Escolha o ID do produto que deseja alterar")

                        # usuario digita
                        Item.ide = input(f"Digite o id do produto: ").strip()
                        print(f"Digite as informacoes novas do produto que deseja alterar")
                        Item.nome = str(input(f"Digite o nome do produto: ").strip().title())
                        Item.preco = float(input(f"Digite o preco do produto: ").replace(",",".").strip())
                        Item.quanti = int(input(f"Digite a quantidade de produto: ").strip())

                        # funcao para editar itens
                        Estoque.atualizar_item(Item)

                    # caso vender
                    case 4:
                        # limpar
                        limpar()

                        # titulo
                        print(f"{30*"-"}Vender produto{30*"-"}")

                        # funcao para listar
                        Estoque.listar_item(Estoque)
                        print(f"Escolha o ID do produto que deseja vender")

                        # usuario digita
                        Item.ide = input(f"Digite o id do produto: ").strip()
                        Item.quanti = int(input(f"Digite a quantidade de produto que deseja vender: ").strip())

                        # funcao para vender
                        Estoque.vender_item(Item)

                    # caso sair
                    case 5:
                        print(f"Saindo do sistema...")
                        break                  

# tratar erros
except Exception as e:
    print(f"ERROR: {e}")
    input(f"Pressione ENTER para continuar")