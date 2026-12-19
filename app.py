
import sqlite3

def login(usuario, senha):
    conexao = sqlite3.connect("laboratorio.db")
    cursor = conexao.cursor()

    consulta = (
        "SELECT * FROM usuarios "
        "WHERE usuario = '" + usuario +
        "' AND senha = '" + senha + "'"
    )

    cursor.execute(consulta)
    resultado = cursor.fetchone()

    conexao.close()

    return resultado is not None


if __name__ == "__main__":
    usuario = input("Usuário: ")
    senha = input("Senha: ")

    if login(usuario, senha):
        print("Login realizado!")
    else:
        print("Usuário ou senha incorretos.")
