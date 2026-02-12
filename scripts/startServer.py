import cred as cred
import time

from scripts.DegPrint import pPrint
from scripts.wakeServer import ping_servidor, enviar_magic_packet
from scripts.sshMinecraftStart import start_minecraft_server

def startServer():
    '''
    Docstring para startServer

    O nome dessa função pode ser um pouco confusa mas ela tem o objetivo de iniciar
    o hardware do servidor externo que vai rodar o minecraft e não o servidor de minecraft
    por si só. 
    
    essa função também utiliza algumas das credenciais informadas em cred.py
    ''' 

    pPrint("checando se o servidor está online...") #checando para ver se o servidor está on
    if ping_servidor(cred.SERVIDOR_IP): 
        pPrint("Servidor online!")
        pPrint("entrando e rodando o servidor!")
        #entrando e rodando o código
        start_minecraft_server()


    else:
        pPrint("Servidor offline Mandando magic packet para ligar ele")
        enviar_magic_packet(cred.SERVIDOR_MAC)

        time.sleep(60) # mude aqui para mudar em quanto tempo em segundos o código espera pelo host

        if ping_servidor(cred.SERVIDOR_IP, tentativas=3):
            pPrint("Servidor iniciado com sucesso!")
            pPrint("entrando e rodando o servidor!")
            start_minecraft_server()
        else:
            pPrint("Servidor não deu respostas", warn='E')