import paramiko
import cred as cred

HOST = cred.SERVIDOR_IP
PORT = cred.PORT
USERNAME = cred.USERNAME
PASSWORD = cred.PASSWORD

SERVER_DIR = cred.SERVER_DIR
JAR_NAME = cred.JAR_NAME
JAVA_ARGS = cred.JAVA_ARGS

def start_minecraft_server():
    '''
    Docstring para start_minecraft_server

    inicia o servidor via ssh em outro computador com base nos argumentos dados no arquivo cred.py (credenciais.py)
    
    obs: HOST e SERVIDOR_IP são nomes usados para as mesmas funcionalidades eu sei que é
    confuso, por esse motivo planejo mudar isso no futuro    
    '''

    client = paramiko.SSHClient()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    client.connect(HOST, PORT, USERNAME, PASSWORD)

    command = (
        f"cd '{SERVER_DIR}' && "
        f"nohup java {JAVA_ARGS} -jar {JAR_NAME} --nogui"
    )
    print(f'rodando o comando: {command}')

    stdin, stdout, stderr = client.exec_command(command)

    err = stderr.read().decode().strip()
    if err:
        print("ERRO:", err)
        #print('\n', stdout.read().decode().strip())
    else:
        print("Servidor iniciado com sucesso!")
        #print('\n', stdout.read().decode().strip())

    client.close()

if __name__ == "__main__":
    start_minecraft_server()
