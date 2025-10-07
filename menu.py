import pygame
import sys
import Constantes

pygame.init()

BRANCO = (255, 255, 255)
PRETO = (0, 0, 0)
VERDE = (0, 255, 0)

LARGURA_TELA = 600
ALTURA_TELA = 600

class Menu:
    def __init__(self):
        self.tela = pygame.display.set_mode((LARGURA_TELA, ALTURA_TELA))
        pygame.display.set_caption("Menu de Jogo")
        self.fonte = pygame.font.Font(None, 74)
        self.fonte_pequena = pygame.font.SysFont('Comic Sans', 40)
        self.opcoes_menu = ["Iniciar Jogo", "Sair"]
        self.opcao_selecionada = 0
        self.executando = True
        self.tela = pygame.display.set_mode((Constantes.largura, Constantes.altura))
        self.relogio = pygame.time.Clock()
        self.fimJogo = False
        """self.sprites = self.carregar_sprites()
        self.frame = 0
        self.last_update = pygame.time.get_ticks()
        self.animation_cooldown = 100
        self.velocidade = 7 """

    def desenhar_texto(self, texto, fonte, cor, superficie, x, y):
        objeto_texto = fonte.render(texto, True, cor)
        retangulo_texto = objeto_texto.get_rect()
        retangulo_texto.topleft = (x, y)
        superficie.blit(objeto_texto, retangulo_texto)

    def iniciar_jogo(self):
        import Main
        Main.game.rodarJogo()

    def loop_principal(self):
        while self.executando:
            self.tela.fill(PRETO)
            self.desenhar_texto("Jogo da Cobrinha", self.fonte, BRANCO, self.tela, 100, 50)
            self.tela.blit(Constantes.cobrinha_oficial, [0, 100])

            for i, opcao in enumerate(self.opcoes_menu):
                cor = VERDE if i == self.opcao_selecionada else BRANCO
                self.desenhar_texto(opcao, self.fonte_pequena, cor, self.tela, 350, 200 + i * 60)

            for evento in pygame.event.get():
                if evento.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if evento.type == pygame.KEYDOWN:
                    if evento.key == pygame.K_UP:
                        self.opcao_selecionada = (self.opcao_selecionada - 1) % len(self.opcoes_menu)
                    if evento.key == pygame.K_DOWN:
                        self.opcao_selecionada = (self.opcao_selecionada + 1) % len(self.opcoes_menu)
                    if evento.key == pygame.K_RETURN:
                        if self.opcao_selecionada == 0:
                            self.iniciar_jogo()
                            self.executando = False
                        if self.opcao_selecionada == 1:
                            pygame.quit()
                            sys.exit()

            pygame.display.update()

if __name__ == "__main__":
    menu = Menu()
    menu.loop_principal()
