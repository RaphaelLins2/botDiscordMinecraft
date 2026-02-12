from datetime import datetime

def pPrint(text, warn ='L'):
    '''
    Docstring para pPrint
    apenas um simples print de debug com um T flip Flop
    
    :param text: o texto que você quer printar 

    :param warn: esse aqui é qual tipo de mensagem vai ser no terminal:
    L - mensagem de log (default)
    W - aviso, importante resaltar porém não é fatal
    E - Erro, alguma coisa deu errado e a função não pode ser concluida
    '''
    isDebugMode=True

    str(text)
    
    #pegando o horário de datetime e convertendo para um formato 24 horas
    agora = datetime.now()
    agoraFormatado = agora.strftime('%H:%M:%S')

    if isDebugMode:
        match warn:
            case 'L':
                print(f'[LOG] {agoraFormatado}: {text}')
            
            case 'W':
                print(f'[WARN] {agoraFormatado}: {text}')

            case 'E':
                print(f'[ERRO] {agoraFormatado}: {text}')

if __name__ == "__main__":
    pPrint('log example')
    pPrint('warn example', warn='W')
    pPrint('error example', warn='E')