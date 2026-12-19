
import sqlite3
import getpass
import hashlib
import os
import hmac


def criar_hash(senha, salt=None):
    if salt is None:
        salt = os.urandom(16)

    hash_senha = hashlib.pbkdf2_hmac(
        "sha256",
        senha.encode("utf-8"),
        salt,
        600_000
    )

    return salt, hash_senha


def verificar_senha(senha, salt, hash_armazenado):
    _, hash_calculado = criar_hash(senha, salt)

    return hmac.compare_digest(
        hash_calculado,
        hash_armazenado
    )


def login(usuario, senha):
    try:
        with sqlite3.connect("laboratorio.db") as conexao:
            cursor = conexao.cursor()

            cursor.execute(
                "SELECT usuario, salt, senha_hash FROM usuarios WHERE usuario = ?",
                (usuario,)
            )

            resultado = cursor.fetchone()

            if resultado is None:
                return False

            _, salt, senha_hash = resultado

            return verificar_senha(
                senha,
                salt,
                senha_hash
            )

    except sqlite3.Error:
        return False


if __name__ == "__main__":
    usuario = input("Usuário: ")
    senha = getpass.getpass("Senha: ")

    if login(usuario, senha):
        print("Login realizado!")
    else:
        print("Usuário ou senha incorretos.")
