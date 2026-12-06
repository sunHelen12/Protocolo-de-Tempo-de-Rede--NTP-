import json
import math
import socket
import time

HOST = "127.0.0.1"
PORT = 12300


def main():
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as servidor:
        servidor.bind((HOST, PORT))
        print(f"Servidor aguardando solicitações em {HOST}:{PORT}")

        while True:
            dados, endereco_cliente = servidor.recvfrom(4096)
            t2 = time.time()

            try:
                solicitacao = json.loads(dados.decode("utf-8"))

                if not isinstance(solicitacao, dict):
                    raise ValueError("A mensagem deve ser um objeto JSON.")

                valor_t1 = solicitacao.get("t1")
                if isinstance(valor_t1, bool) or not isinstance(valor_t1, (int, float)):
                    raise ValueError("'t1' deve ser um número.")

                t1 = float(valor_t1)
                if not math.isfinite(t1):
                    raise ValueError("'t1' deve ser um número finito.")

            except (UnicodeDecodeError, ValueError, OverflowError) as erro:
                print(f"Solicitação inválida de {endereco_cliente}: {erro}")
                continue

            t3 = time.time()
            resposta = {
                "t1": t1,
                "t2": t2,
                "t3": t3,
            }
            dados_resposta = json.dumps(resposta).encode("utf-8")
            servidor.sendto(dados_resposta, endereco_cliente)

            print(
                f"Atendido {endereco_cliente}: "
                f"t1={t1:.6f}, t2={t2:.6f}, t3={t3:.6f}"
            )


if __name__ == "__main__":
    main()