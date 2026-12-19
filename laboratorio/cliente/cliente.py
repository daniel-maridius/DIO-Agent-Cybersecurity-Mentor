
import socket

HOST = "127.0.0.1"
PORTA = 5050


def conectar_servidor():
    print("DIO CYBERSECURITY LAB")
    print("=== CLIENTE DE TESTES ===")

    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as cliente:
            cliente.settimeout(5)
            cliente.connect((HOST, PORTA))

            mensagem = "Ola, servidor! Sou o cliente do laboratorio."
            cliente.sendall(mensagem.encode("utf-8"))

            resposta = cliente.recv(1024).decode("utf-8")

            print("\n[OK] Conexão estabelecida.")
            print(f"[SERVIDOR] {resposta}")

    except ConnectionRefusedError:
        print("[ERRO] Servidor não está disponível.")

    except socket.timeout:
        print("[ERRO] Tempo de conexão esgotado.")


if __name__ == "__main__":
    conectar_servidor()

