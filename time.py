import pygame, sys, time

pygame.init()
LARGEUR, HAUTEUR = 500, 300
ecran = pygame.display.set_mode((LARGEUR, HAUTEUR))
pygame.display.set_caption("Chrono Challenge")
font = pygame.font.Font(None, 48)
clock = pygame.time.Clock()

demarre = False
debut = 0
temps_final = None

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if not demarre:
                # démarrer le chrono
                demarre = True
                debut = time.time()
                temps_final = None
            else:
                # arrêter le chrono
                demarre = False
                temps_final = round(time.time() - debut, 2)

    # Affichage
    ecran.fill((30, 30, 30))
    
    if demarre:
        temps = round(time.time() - debut, 2)
        texte = font.render(f"{temps:.2f} s", True, (255, 255, 255))
        ecran.blit(texte, (LARGEUR//2 - 70, HAUTEUR//2 - 50))
    elif temps_final is not None:
        ecart = abs(5.00 - temps_final)
        score = max(0, int(100 - ecart*20))  # 100 si parfait
        resultat = font.render(f"{temps_final:.2f} s", True, (255, 255, 0))
        points = font.render(f"Score : {score}", True, (0, 200, 0))
        ecran.blit(resultat, (LARGEUR//2 - 70, HAUTEUR//2 - 70))
        ecran.blit(points, (LARGEUR//2 - 80, HAUTEUR//2))
    else:
        consigne = font.render("Clique pour démarrer", True, (200, 200, 200))
        ecran.blit(consigne, (LARGEUR//2 - 160, HAUTEUR//2 - 20))

    pygame.display.flip()
    clock.tick(60)
