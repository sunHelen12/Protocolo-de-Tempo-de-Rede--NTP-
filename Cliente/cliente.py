import json
import socket
import time
from datetime import datetime

HOST_SERVIDOR = "127.0.0.1"
PORTA_SERVIDOR = 12300
TEMPO_LIMITE = 2.0


def formatar(horario):
    return datetime.fromtimestamp(horario).strftime("%H:%M:%S.%f")


def main():
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as cliente:
        cliente.settimeout(TEMPO_LIMITE)

        t1 = time.time()
        solicitacao = json.dumps({"t1": t1}).encode("utf-8")
        cliente.sendto(solicitacao, (HOST_SERVIDOR, PORTA_SERVIDOR))

        try:
            dados, _ = cliente.recvfrom(4096)
            t4 = time.time()
        except socket.timeout:
            print(f"O servidor não respondeu em {TEMPO_LIMITE} segundos.")
            return

    resposta = json.loads(dados.decode("utf-8"))
    if resposta.get("t1") != t1:
        print("A resposta recebida não corresponde à solicitação enviada.")
        return

    t2 = resposta["t2"]
    t3 = resposta["t3"]

    offset = ((t2 - t1) + (t3 - t4)) / 2
    delay = (t4 - t1) - (t3 - t2)

    print(f"T1 (envio do cliente):        {formatar(t1)}")
    print(f"T2 (recebimento no servidor): {formatar(t2)}")
    print(f"T3 (envio do servidor):       {formatar(t3)}")
    print(f"T4 (recebimento no cliente):  {formatar(t4)}")
    print()
    print(f"Offset: {offset:+.6f} s")
    print(f"Delay:  {delay:.6f} s")
    print()

    agora = time.time()
    print(f"Horário local:          {formatar(agora)}")
    print(f"Horário local ajustado: {formatar(agora + offset)}")


if __name__ == "__main__":
    main()
