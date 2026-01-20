# importar
import sqlite3

# funcao para conectar o banco
def get_connect():
    # try e except
    try:
        # conecta ao banco "controle.db"
        conexao = sqlite3.connect("controle.db")
        print("Conexão bem sucedida!")
        return conexao
    
    except sqlite3.Error as e:
        print(f"Falha na conexao {e}")
        return None