import subprocess
import socket
import time
from scripts.DegPrint import pPrint


def ping_servidor(host, tentativas=1, timeout=1):
    """
    Docstring para ping_servidor

    Retorna True se o host responder ao ping
    """

    pPrint('pingando o host')
    
    comando = [
        "ping",
        "-c", str(tentativas),   # quantidade de pacotes
        "-W", str(timeout),      # timeout em segundos
        host
    ]

    resultado = subprocess.run(
        comando,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )

    return resultado.returncode == 0


def enviar_magic_packet(mac, broadcast="255.255.255.255", porta=9):
    """
    Docstring para enviar_magic_packet

    Checa se o host está ligado, se não
    envia Magic Packet (Wake-on-LAN)
    """
    mac = mac.replace(":", "").replace("-", "").lower()

    if len(mac) != 12:
        raise ValueError("ERRO: foi inserido um MAC errado!")

    magic_packet = bytes.fromhex("ff" * 6 + mac * 16)

    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)
        sock.sendto(magic_packet, (broadcast, porta))
    pPrint("foi enviado um magic packet para o host!")
        


if __name__ == "__main__":
    SERVIDOR_IP = "192.168.0.226"
    SERVIDOR_MAC = "f4:b5:20:65:7f:59"

    print("Verificando status do servidor...")

    if ping_servidor(SERVIDOR_IP):
        print("Servidor online")
    else:
        print("Servidor offline")
        print("Enviando Wake-on-LAN...")
        enviar_magic_packet(SERVIDOR_MAC)

        # Aguarda o boot
        time.sleep(60)

        if ping_servidor(SERVIDOR_IP, tentativas=3):
            print("Servidor iniciou com sucesso")
        else:
            print("Servidor ainda não respondeu ao ping")
