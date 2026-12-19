
import socket
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
ARQUIVO_LOG = BASE_DIR / "logs" / "eventos.log"

HOST = "127.0.0.1"
PORTA = 5050


def registrar_evento(mensagem):
    horario = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(ARQUIVO_LOG, "a", encoding="utf-8") as arquivo:
        arquivo.write(f"[{horario}] {mensagem}\n")


def iniciar_servidor():
    print("DIO CYBERSECURITY LAB")
    print("Administrador de segurança iniciado.")

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as servidor:
        servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        servidor.bind((HOST, PORTA))
        servidor.listen(5)

        print(f"Servidor aguardando conexões em {HOST}:{PORTA}")
        registrar_evento("Servidor iniciado.")

        while True:
            conexao, endereco = servidor.accept()

            with conexao:
                print(f"\nConexão recebida de {endereco[0]}")
                registrar_evento(f"Conexão recebida de {endereco[0]}")

                mensagem = conexao.recv(1024).decode("utf-8")
                print(f"Mensagem recebida: {mensagem}")

                registrar_evento(f"Mensagem recebida: {mensagem}")

                resposta = "Conexão recebida pelo administrador."
                conexao.sendall(resposta.encode("utf-8"))


if __name__ == "__main__":
    iniciar_servidor()

