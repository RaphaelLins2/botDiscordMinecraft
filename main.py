import discord #conversar com a API do discord
import subprocess # para fazer com que o bot possa rodar códigos/scripts
import random as rng
import threading

from scripts.startServer import startServer
from discord.ext import commands
from scripts.DegPrint import pPrint
from botToken import botToken # o token, só pra nmg pegar enquanto eu to em call, sempre bom
# nome do bot felequito

prefixoDoBot='.'

intents = discord.Intents.all()
bot = commands.Bot(prefixoDoBot, intents=intents)
serverRunning = False
processPool = []


# ajuda/debug bot ---------------------------
@bot.event
async def on_ready():
    print(f"Bot conectado como {bot.user}")

@bot.command()
async def ping(ctx):
    '''
    testa qual o ping atual do bot
    '''
    await ctx.reply(f':ping_pong:Pong! ({round(bot.latency * 1000)}ms)', file=discord.File('./imagens/pong.png'))
    pPrint('usuario pingado')
# ajuda/debug bot ---------------------------

# MINECRAFT --------------------------------
@bot.command()
async def start(ctx):
    '''
    inicia o servidor de minecraft (tem que ser configurado antes)
    '''
    await ctx.reply('mandando mensagem pra luca iniciar o servidor!')
    
    pPrint(f'user "{ctx.author.name}" pediu para iniciar o servidor')

    threadServer = threading.Thread(target=startServer)
    threadServer.start()

# MINECRAFT --------------------------------

# funnies ----------------------------------
@bot.command()
async def titiolu(ctx):
    '''
    O quão amigo de titio Lu essa pessoa é?
    '''
    porcentagemTitioLu = rng.randint(0,100)
    dicipulo = str((ctx.message.content)).removeprefix('.titioLu ')
    await ctx.reply(f'{dicipulo} é {porcentagemTitioLu}% amigão com titio lu')  
    pPrint(f'{dicipulo} é {porcentagemTitioLu}% amigão com titio lu')    

@bot.command()
async def recomendar(ctx):
    '''
    Dá uma recomendação sobre o que o usuário deve fazer
    '''
    pPrint('dando uma recomendação do que o usuário deve fazer')
    recomendacoes = [
        'você deveria ler The moon on a rainy night',
        'que tal você ler The guy i was interested in wasnt a guy at all',
        'começe a aprender algo novo como uma língua',
        'ler love bullet duhh',
        'ser mais gay',
        'forcefem',
        'você sabe',
        'ver my little witch academy na netflix',
        'é óbvio, sair dessa tela',
    ]
    await ctx.send(f'sua recomendação é: {recomendacoes[rng.randint(0,len(recomendacoes)-1)]}')

@bot.command()
async def gay(ctx):
    '''
    mostra algo gay
    '''
    await ctx.reply('Aqui:', file=discord.File('./imagens/gay.png'))

@bot.command()
async def uau(ctx):
    '''
    mostra algo bem uau
    '''
    await ctx.reply('Aqui:', file=discord.File('./imagens/lamello.gif'))



#comando para quando alguém falar algo o bot manda mensagem

bot.run(botToken)