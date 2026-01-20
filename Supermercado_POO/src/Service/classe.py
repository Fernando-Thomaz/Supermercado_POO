# importar
from Model.connection import *
from passlib.hash import pbkdf2_sha256 as sha256
from Model.connection import *
import os

# classe de usuario
class Usuario:
    # construtor
    def __init__(self, ide: int, nome: str, email: str, senha: str, admin: int):
        self.__nome = nome
        self.__email = email
        self.__senha = senha
        self.__ide = ide
        self.__admin = admin

    # get e set
    @property
    def admin(self):
        return self.__admin

    @admin.setter
    def admin(self, admin):
        self.__admin = admin
    
    @property
    def ide(self):
        return self.__ide

    @ide.setter
    def ide(self, ide):
        self.__ide = ide

    @property
    def nome(self):
        return self.__nome

    @nome.setter
    def nome(self, nome):
        self.__nome = nome

    @property
    def email(self):
        return self.__email

    @email.setter
    def email(self, email):
        self.__email = email

    @property
    def senha(self):
        return self.__senha

    @senha.setter
    def senha(self, senha):
        self.__senha = senha

# classe de usuarioss
class Usuarioss:
    # construtor
    def __init__(self):
        self.__usuarioss = {}

    # get e set
    @property
    def usuarioss(self):
        return self.__usuarioss
    
    @usuarioss.setter
    def usuarioss(self, usuarioss):
        self.__usuarioss = usuarioss
    
    # função listar usuario
    def listar_usuario(self):
        # trata erros
        try:
            # conecta ao banco
            conn = get_connect()

            # comanda o banco
            cursor = conn.cursor()

            # executa o codigo no sql
            cursor.execute('SELECT ID, NOME, EMAIL, SENHA, ADMIN FROM TB_USUARIO')
        
            # salva as coisas selecionadas
            self.usuarioss = cursor.fetchall()

            # se tiver usuarios
            if self.usuarioss:
                print(f'{30*'-'}Lista de usuarios{30*'-'}')
                print(f"ID | NOME | EMAIL | SENHA | ADMIN")

                # mostrar os usuarios
                for u in self.usuarioss:
                    print(f'| {u}')
                input(f"Pressione ENTER para continuar")

            # se nao tiver usuarios
            else:
                print('Nenhum produto encontrado!')
                input(f"Pressione ENTER para continuar")

        # tratar erros
        except Exception as e:
            print(f'Falha ao listar usuario: {e}')
            input(f"Pressione ENTER para continuar")

    # função para excluir usuario
    def excluir_usuario(self):
        # tratar erros
        try:
            # conecta ao banco
            conn = get_connect()

            # comanda o banco
            cursor = conn.cursor()

            # deleta as informacoes
            cursor.execute("DELETE FROM TB_USUARIO WHERE ID = ?", (self.ide,))

            # salvar no banco
            conn.commit()
            print(f"Usuario exlcuido com sucesso!!")
            input(f"Pressione ENTER para continuar")

        # tratar erros
        except Exception as e:
            print(f'Falha ao editar usuario: {e}')
            input(f"Pressione ENTER para continuar")

    # funcao para alterar usuario
    def alterar_usuario(self):
        # tratar erros
        try:
            # conecta ao banco
            conn = get_connect()

            # comanda o banco
            cursor = conn.cursor()

            # criptografa a senha
            senha = sha256.hash(self.senha)

            # atualiza as informações
            cursor.execute("UPDATE TB_USUARIO SET NOME = ?, EMAIL = ?, SENHA = ? WHERE ID = ?", (self.nome, self.email, senha, self.ide))

            # salvar no banco
            conn.commit()
            print(f"Produto alterado com sucesso!!")
            input(f"Pressione ENTER para continuar")

        # tratar erros
        except Exception as e:
            print(f'Falha ao editar produto: {e}')
            input(f"Pressione ENTER para continuar")

    # função para criar usuario
    def criar_usuario(self):
        # tratar erros
        try:
            # conecta ao banco
            conn = get_connect()

            # comanda o banco
            cursor = conn.cursor()

            # criptografa
            senha = sha256.hash(self.senha)

            # executa codigos na sql
            cursor.execute('INSERT INTO TB_USUARIO(NOME, EMAIL, SENHA) VALUES (?, ?, ?)', (self.nome, self.email, senha))

            # commita no banco
            conn.commit()
            print('Usuário cadastrado com sucesso!')
            input(f"Pressione ENTER para continuar")
            return True

        # trata erros
        except Exception as e:
            print(f'Falha ao criar usuario: {e}')
            input(f"Pressione ENTER para continuar")
            return False

    # função admin
    def menu_admin(self):
        try:
            # conectar ao banco
            conn = get_connect()

            # controlar o banco
            cursor = conn.cursor()

            # executa o comando em sql
            cursor.execute('SELECT SENHA, ADMIN FROM TB_USUARIO WHERE EMAIL = ?', (self.email,))

            # guarda em uma variavel
            result = cursor.fetchone()

            # se tiver algo na variavel
            if result:
                # verifica se a senha esta certa
                if sha256.verify(self.senha, result[0]) == True:
                    print(f'Login feito com sucesso!')
                    
                    # se o usuario tiver o admin
                    if result[1] == 1:
                        print(f'Admin conectado')
                        return True
                    return False

            # se nao
            else: 
                print(f'Erro no login')
                return False

        # tratar erros
        except Exception as e:
            print(f'Falha ao logar na conta: {e}')
            input(f"Pressione ENTER para continuar")

    # função para logar conta
    def logar_usuario(self):
        try:
            # conectar ao banco
            conn = get_connect()

            # controlar o banco
            cursor = conn.cursor()

            # execute o codigo em sql
            cursor.execute('SELECT SENHA FROM TB_USUARIO WHERE EMAIL = ?', (self.email,))

            # guarda o resultado em uma variavel
            result = cursor.fetchone()
            
            # se tiver algo na variavel
            if result:
                # verifica a senha
                if sha256.verify(self.senha, result[0]) == True:
                    print(f'Login feito com sucesso!')
                    return True

            # se nao
            else: 
                print(f'Erro no login')
                return False

        # tratar erros
        except Exception as e:
            print(f'Falha ao logar na conta: {e}')
            input(f"Pressione ENTER para continuar")

# classe de produto
class Item:
    # construtor
    def __init__(self, ide: int, nome: str, preco: float, quanti: int):
        self.__nome = nome
        self.__preco = preco
        self.__quanti = quanti
        self.__ide = ide

    # get e set
    @property
    def ide(self):
        return self.__ide

    @ide.setter
    def ide(self, ide):
        self.__ide = ide

    @property
    def nome(self):
        return self.__nome

    @nome.setter
    def nome(self, nome):
        self.__nome = nome

    @property
    def preco(self):
        return self.__preco

    @preco.setter
    def preco(self, preco):
        self.__preco = preco

    @property
    def quanti(self):
        return self.__quanti

    @quanti.setter
    def quanti(self, quanti):
        self.__quanti = quanti

# classe do estoque de produto
class Estoque:
    # construtor
    def __init__(self):
        self.__estoque = {}

    # get e set
    @property
    def estoque(self):
        return self.__estoque
    
    @estoque.setter
    def estoque(self, estoque):
        self.__estoque = estoque
        
    # CRUD
    # funcao para cadastrar item
    def cadastrar_item(self):
        # tratar erros
        try:
            # conecta ao banco
            conn = get_connect()

            # controlar banco
            cursor = conn.cursor()

            # executa em sql
            cursor.execute('INSERT INTO TB_PRODUTO(NOME, PRECO, QUANTIDADE) VALUES(?, ?, ?)', (self.nome, self.preco, self.quanti))

            # commita o banco
            conn.commit()
            print('Produto cadastrado com sucesso!!')
            input('Pressione ENTER para continuar')

        # trata erros
        except Exception as e:
            print(f'Falha ao cadastrar produto: {e}')
            input(f"Pressione ENTER para continuar")

    # funcao para listar itens
    def listar_item(self):
        # trata erros
        try:
            # conecta ao banco
            conn = get_connect()

            # comanda o banco
            cursor = conn.cursor()

            # executa o codigo no sql
            cursor.execute('SELECT ID, NOME, PRECO, QUANTIDADE FROM TB_PRODUTO')
        
            # salva as coisas selecionadas
            self.estoque = cursor.fetchall()

            # se tiver usuarios
            if self.estoque:
                print(f'{30*'-'}Lista de produtos!{30*'-'}')
                print(f"ID | DESCRIÇÂO | PREÇO | QUANTIDADE")

                # mostrar os usuarios
                for u in self.estoque:
                    print(f'| {u}')
                input(f"Pressione ENTER para continuar")

            # se nao tiver usuarios
            else:
                print('Nenhum produto encontrado!')
                input(f"Pressione ENTER para continuar")

        # tratar erros
        except Exception as e:
            print(f'Falha ao listar usuario: {e}')
            input(f"Pressione ENTER para continuar")

    # funcao para editar itens
    def atualizar_item(self):
        # tratar erros
        try:
            # conecta ao banco
            conn = get_connect()

            # comanda o banco
            cursor = conn.cursor()

            # atualiza as informações
            cursor.execute("UPDATE TB_PRODUTO SET NOME = ?, PRECO = ?, QUANTIDADE = ? WHERE ID = ?", (self.nome, self.preco, self.quanti, self.ide))

            # salvar no banco
            conn.commit()
            print(f"Produto alterado com sucesso!!")
            input(f"Pressione ENTER para continuar")

        # tratar erros
        except Exception as e:
            print(f'Falha ao editar produto: {e}')
            input(f"Pressione ENTER para continuar")

# funcao para vender itens
    def vender_item(self):
        # tratar erros
        try:
            # conecta ao banco
            conn = get_connect()

            # comanda o banco
            cursor = conn.cursor()

            # executa no sql
            cursor.execute('SELECT QUANTIDADE FROM TB_PRODUTO WHERE ID = ?', (self.ide))

            # salva a quantidade selecionada em uma variavel
            quantidade = cursor.fetchone()
            
            # se a quantidade disponivel ser menor do que a quantidade pedida
            if quantidade[0] < self.quanti:
                print(f'Não temos essa quantidade no estoque')
                input(f"Pressione ENTER para continuar")

            # se nao
            else:
                # diminui a quantidade disponivel pela quantidade pedida
                quantidade = quantidade[0] - self.quanti

                # atualiza os dados de quantidade
                cursor.execute('UPDATE TB_PRODUTO SET QUANTIDADE = ? WHERE ID = ? ', (quantidade, self.ide))

                # comita no banco
                conn.commit()
                print(f"Produto vendido com sucesso!")
                input(f"Pressione ENTER para continuar")

        # tratar erros
        except Exception as e:
            print(f'Falha ao vender produto: {e}')
            input(f"Pressione ENTER para continuar")

# funcao para deletar itens
    def excluir_item(self):
        # tratar erros
        try:
            # conecta ao banco
            conn = get_connect()

            # comanda o banco
            cursor = conn.cursor()

            # executa no sql
            cursor.execute('DELETE FROM TB_PRODUTO WHERE ID = ?', (self.ide))

            # comita no banco
            conn.commit()
            print(f"Produto vendido com sucesso!")
            input(f"Pressione ENTER para continuar")

        # tratar erros
        except Exception as e:
            print(f'Falha ao vender produto: {e}')
            input(f"Pressione ENTER para continuar")