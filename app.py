import pygame
from pygame.locals import *
from sys import exit
from random import randint

pygame.init()

pygame.mixer.init()
pygame.mixer.music.load("sons/motor.mp3")  
pygame.mixer.music.set_volume(0.3)
som_batida = pygame.mixer.Sound("sons/batida.mp3")
som_batida.set_volume(0.6)

largura = 640
altura = 480
relogio = pygame.time.Clock()
velocidade_jogo = 5

janela = pygame.display.set_mode((largura, altura))
pygame.display.set_caption("Avião Horizontal")
fonte = pygame.font.SysFont('arial', 40, True, True)

fundo = pygame.image.load("img/cenario.png").convert()
fundo_x1 = 0
fundo_x2 = largura  

aviao = pygame.image.load("img/aviao.png").convert_alpha()
aviao = pygame.transform.scale(aviao, (100, 70))

inimigo = pygame.image.load("img/balao2.png").convert_alpha()
inimigo = pygame.transform.scale(inimigo, (80, 60))

limite_superior = 20
limite_inferior = altura - 90  

def reiniciar_jogo():
    global x, y, x_inimigo, y_inimigo, pontos, velocidade_jogo, fundo_x1, fundo_x2, game_over

    x = 80    
    y = altura // 2 - 40

    x_inimigo = largura + 100
    y_inimigo = randint(limite_superior, limite_inferior)

    pontos = 0
    velocidade_jogo = 5

    fundo_x1 = 0
    fundo_x2 = largura

    game_over = False
    pygame.mixer.music.play(-1)

reiniciar_jogo()

rodando = True
while rodando:
    relogio.tick(60)

    for evento in pygame.event.get():
        if evento.type == QUIT:
            pygame.quit()
            exit()

        if evento.type == KEYDOWN and evento.key == K_SPACE and game_over:
            reiniciar_jogo()

    if not game_over:

        fundo_x1 -= velocidade_jogo
        fundo_x2 -= velocidade_jogo

        if fundo_x1 <= -largura:
            fundo_x1 = largura
        if fundo_x2 <= -largura:
            fundo_x2 = largura

        teclas = pygame.key.get_pressed()
        if teclas[K_UP]:
            y -= 6 + int(pontos * 0.1)
        if teclas[K_DOWN]:
           y += 6 + int(pontos * 0.1)

        
        if y < limite_superior:
            y = limite_superior
        
        if y > limite_inferior:     
            game_over = True        
            pygame.mixer.music.stop()
            som_batida.play()       
            y = limite_inferior

        x_inimigo -= velocidade_jogo

        if x_inimigo < -100:
            x_inimigo = largura + 120
            y_inimigo = randint(limite_superior, limite_inferior)
            pontos += 1
            velocidade_jogo += 0.3

        ret_jogador = pygame.Rect(x + 20, y + 10, 60, 50)
        ret_inimigo = pygame.Rect(x_inimigo + 10, y_inimigo + 10, 60, 40)

        if ret_jogador.colliderect(ret_inimigo):
            game_over = True
            pygame.mixer.music.stop()
            som_batida.play()

    janela.blit(fundo, (fundo_x1, 0))
    janela.blit(fundo, (fundo_x2, 0))

    janela.blit(aviao, (x, y))
    janela.blit(inimigo, (x_inimigo, y_inimigo))

    

    if game_over:
        mensagem = fonte.render("GAME OVER!", True, (255, 0, 0))
        msg2 = fonte.render("Pressione ESPAÇO", True, (255, 255, 255))
        janela.blit(mensagem, (160, 180))
        janela.blit(msg2, (120, 240))

    pygame.display.update()
