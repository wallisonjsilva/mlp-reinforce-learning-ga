import pygame
import math

# Inicialização do Pygame
pygame.init()

# Definições da tela
LARGURA_TELA = 1216
ALTURA_TELA = 789
tela = pygame.display.set_mode((LARGURA_TELA, ALTURA_TELA))
pygame.display.set_caption("Jogo de Corrida")

# Cores (em formato RGB)
PRETO = (0, 0, 0)
BRANCO = (255, 255, 255)
VERDE = (0, 255, 0)
CINZA = (100, 100, 100)
AZUL = (0, 0, 255)
VERMELHO = (255, 0, 0)

# Carregando as imagens
try:
    pista = pygame.image.load('pista.png')
    carro_img = pygame.image.load('carro.png')
except pygame.error as e:
    print(f"Erro ao carregar imagens: {e}")
    # Criando imagens placeholder caso as originais não sejam encontradas
    pista = pygame.Surface((LARGURA_TELA, ALTURA_TELA))
    pista.fill(CINZA)
    pygame.draw.rect(pista, VERDE, (100, 0, LARGURA_TELA - 200, ALTURA_TELA))
    carro_img = pygame.Surface((50, 100))
    carro_img.fill(BRANCO)

# Redimensionando o carro
carro_img = pygame.transform.scale(carro_img, (20, 40))
carro = carro_img.get_rect()

# Posição inicial do carro
carro.x = 150
carro.y = 300

# Variáveis de movimento
velocidade = 5
angulo = 0
velocidade_rotacao = 5

# --- ### NOVO: Variáveis de tempo e score ### ---
start_time = 0
distancia_total = 0.0
prev_center = carro.center

# Fonte para texto
fonte = pygame.font.Font(None, 50)
fonte_pequena = pygame.font.Font(None, 35) # ### NOVO: Fonte menor para mensagens

# Função para exibir mensagem de batida
def mensagem_batida():
    texto = fonte.render("Batida! Reiniciando...", True, PRETO)
    tela.blit(texto, (LARGURA_TELA // 2 - texto.get_width() // 2, ALTURA_TELA // 2 - texto.get_height() // 2))
    pygame.display.flip()
    pygame.time.wait(2000)

# ### ALTERADO: Mensagem de vitória agora mostra o score final ###
def mensagem_vitoria(score_final, tempo_final):
    tela.fill(BRANCO) # Limpa a tela para a mensagem
    texto_vitoria = fonte.render("Você ganhou!", True, PRETO)
    texto_tempo = fonte_pequena.render(f"Seu tempo: {tempo_final:.2f} segundos", True, PRETO)
    texto_score = fonte_pequena.render(f"Score Final: {score_final}", True, PRETO)

    tela.blit(texto_vitoria, (LARGURA_TELA // 2 - texto_vitoria.get_width() // 2, ALTURA_TELA // 2 - 80))
    tela.blit(texto_tempo, (LARGURA_TELA // 2 - texto_tempo.get_width() // 2, ALTURA_TELA // 2 - 20))
    tela.blit(texto_score, (LARGURA_TELA // 2 - texto_score.get_width() // 2, ALTURA_TELA // 2 + 20))
    
    pygame.display.flip()
    pygame.time.wait(3000) # Mostra a mensagem por 3 segundos

# --- sensores: (código dos sensores permanece o mesmo) ---
def desenhar_sensores():
    NUM_SENSORES = 10
    MAX_DIST = 400
    TOLERANCIA = 40

    def color_close(c1, c2, tol=TOLERANCIA):
        return abs(c1[0]-c2[0]) <= tol and abs(c1[1]-c2[1]) <= tol and abs(c1[2]-c2[2]) <= tol

    distances = []
    cx, cy = carro.center
    base_angle = -angulo
    for i in range(NUM_SENSORES):
        theta = math.radians(base_angle + i * (360 / NUM_SENSORES))
        dx = math.cos(theta)
        dy = math.sin(theta)
        hit_x, hit_y = cx, cy
        dist = 0
        while dist < MAX_DIST:
            x = int(cx + dx * dist)
            y = int(cy + dy * dist)
            if not (0 <= x < LARGURA_TELA and 0 <= y < ALTURA_TELA):
                hit_x, hit_y = max(0, min(x, LARGURA_TELA-1)), max(0, min(y, ALTURA_TELA-1))
                break
            cor = pista.get_at((x, y))[:3]
            if color_close(cor, AZUL):
                dist += 1
                continue
            if color_close(cor, CINZA):
                hit_x, hit_y = x, y
                break
            dist += 1
        distance = math.hypot(hit_x - cx, hit_y - cy)
        distances.append(distance)
        if distance < 80: cor_linha = VERMELHO
        elif distance < 200: cor_linha = (255, 165, 0)
        else: cor_linha = VERDE
        pygame.draw.line(tela, cor_linha, (cx, cy), (hit_x, hit_y), 2)
        pygame.draw.circle(tela, cor_linha, (hit_x, hit_y), 4)
    return distances

# Loop principal do jogo
rodando = True
while rodando:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            rodando = False

    # Controles do jogador
    teclas = pygame.key.get_pressed()
    if teclas[pygame.K_LEFT]: angulo += velocidade_rotacao
    if teclas[pygame.K_RIGHT]: angulo -= velocidade_rotacao
    if teclas[pygame.K_UP]:
        if start_time == 0:
            start_time = pygame.time.get_ticks()
        carro.x += int(velocidade * pygame.math.Vector2(0, -1).rotate(-angulo).x)
        carro.y += int(velocidade * pygame.math.Vector2(0, -1).rotate(-angulo).y)
    if teclas[pygame.K_DOWN]:
        carro.x -= int(velocidade * pygame.math.Vector2(0, -1).rotate(-angulo).x)
        carro.y -= int(velocidade * pygame.math.Vector2(0, -1).rotate(-angulo).y)

    # calcula deslocamento e acumula no score
    dx = carro.centerx - prev_center[0]
    dy = carro.centery - prev_center[1]
    distancia_total += math.hypot(dx, dy)
    prev_center = carro.center

    # Detecção de colisão
    frente_vetor = pygame.math.Vector2(0, -1).rotate(-angulo)
    ponto_frontal = (carro.centerx + frente_vetor.x * 20, carro.centery + frente_vetor.y * 20)
    
    try:
        cor_pixel_frente = pista.get_at((int(ponto_frontal[0]), int(ponto_frontal[1])))[:3]
        cor_pixel_centro = pista.get_at(carro.center)[:3]

        # Checa batida
        if cor_pixel_centro == CINZA:
            mensagem_batida()
            carro.x, carro.y, angulo = 150, 300, 0
            prev_center = carro.center
            distancia_total = 0
            start_time = 0 # ### NOVO: Reinicia o cronômetro

        # Checa vitória
        if cor_pixel_frente == AZUL:
            # ### ALTERADO: Lógica de score ao vencer ###
            tempo_final_segundos = (pygame.time.get_ticks() - start_time) / 1000.0
            
            # Bônus = um valor alto menos o tempo gasto. max(0, ...) garante que não seja negativo.
            bonus_tempo = max(0, 50000 - (tempo_final_segundos * 500)) 
            
            score_final = int(distancia_total + bonus_tempo)
            
            mensagem_vitoria(score_final, tempo_final_segundos)
            
            # Reinicia tudo para a próxima corrida
            carro.x, carro.y, angulo = 150, 300, 0
            prev_center = carro.center
            distancia_total = 0
            start_time = 0 # ### NOVO: Reinicia o cronômetro

    except IndexError:
        mensagem_batida()
        carro.x, carro.y, angulo = 150, 300, 0
        prev_center = carro.center
        distancia_total = 0
        start_time = pygame.time.get_ticks() # ### NOVO: Reinicia o cronômetro

    # Desenho na tela
    tela.blit(pista, (0, 0))
    distances = desenhar_sensores()

    # --- ### NOVO: Exibição do tempo e score na tela ### ---
    # Calcula o tempo decorrido em segundos
    tempo_decorrido = (pygame.time.get_ticks() - start_time) / 1000
    tempo_texto = fonte.render(f"Tempo: {tempo_decorrido:.2f}s", True, PRETO)
    tela.blit(tempo_texto, (10, 50))
    
    # Exibe o score de distância
    score_texto = fonte.render(f"Distância: {int(distancia_total)}", True, PRETO)
    tela.blit(score_texto, (10, 10))

    # desenha lista compacta das distâncias
    for i, d in enumerate(distances):
        txt = fonte_pequena.render(f"S{i}:{int(d)}", True, PRETO)
        tela.blit(txt, (LARGURA_TELA - 150, 10 + i * 22))

    # Rotaciona e desenha o carro
    carro_rotacionado = pygame.transform.rotate(carro_img, angulo)
    novo_rect = carro_rotacionado.get_rect(center=carro.center)
    tela.blit(carro_rotacionado, novo_rect.topleft)

    pygame.display.flip()
    pygame.time.Clock().tick(60)

pygame.quit()