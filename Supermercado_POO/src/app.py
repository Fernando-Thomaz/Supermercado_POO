# biblioteca
from Model.tabelas import *
from Service.classe import *
from Controller.menu import *
import pwinput
import os

# limpar tela
limpar = lambda:os.system("cls" if os.name == "nt" else "clear")

# criar tabela se nao tiver
criar_tabela_usu()
criar_tabela_pro()

# função de login e cadastrar
def menu_conta():
    while True:
        try:
            limpar()
            #menu
            print(f"{30*"-"}Conta{30*"-"}")
            print(f"1 - Cadastrar")
            print(f"2 - Login")
            print(f"3 - Admin")
            print(f"4 - Sair")

            # usuario escolhe
            escolha = int(input(f"Escolha uma opção: ").strip())
            
            # opções
            match escolha:
                # caso cadastrar usuario
                case 1:
                    # usuario digita
                    Usuario.nome = str(input(f'Digite o nome da conta: ').strip().title())
                    Usuario.email = str(input(f'Digite o email da conta: ').strip().title())
                    Usuario.senha = pwinput.pwinput(prompt='Digite a senha da conta: ').strip()

                    # se as variaveis de nome email e senha tiver algo
                    if Usuario.nome:
                        if Usuario.email:
                            if Usuario.senha:
                                # cria usuario
                                if Usuarioss.criar_usuario(Usuario) == True:
                                    menu_principal(Usuario)

                # caso login usuario
                case 2:
                    # usuario digita
                    Usuario.email = str(input(f'Digite o email da conta: ').strip().title())
                    Usuario.senha = str(pwinput.pwinput(prompt='Digite a senha da conta: ').strip())

                    # se existir usuario
                    if Usuarioss.logar_usuario(Usuario) == True:
                        menu_principal(Usuario)

                # caso admin
                case 3:
                    # usuario digita
                    Usuario.email = str(input(f'Digite o email da conta: ').strip().title())
                    Usuario.senha = str(pwinput.pwinput(prompt='Digite a senha da conta: ').strip())

                    # se o usuario tiver admin
                    if Usuarioss.menu_admin(Usuario) == True:
                        admin(Usuario)

                # caso sair
                case 4:
                    print(f'Saindo do sistema...')
                    exit()

        # tratar erros
        except Exception as e:
            print(f"ERROR: {e}")
            input(f"Pressione ENTER para continuar")

# so roda o codigo se a branch for main
if __name__ == '__main__':
    menu_conta()