# elements.py : les objets du jeu (Bloc, Piece, Joueur)
import pygame
from reglages import *


class Bloc:
    def __init__(self, x, y, largeur, hauteur, genre):
        self.rect = pygame.Rect(x, y, largeur, hauteur)
        self.genre = genre        # "brique", "question", "pierre" ou "tuyau"
        self.utilise = False      # un bloc surprise ne donne qu'une pièce
        self.police = pygame.font.Font(None, 44)

    def frapper(self):
        # Appelé quand Mario tape le bloc par en dessous.
        # Renvoie True si une pièce sort du bloc.
        if self.genre == "question" and not self.utilise:
            self.utilise = True
            return True
        return False

    def dessiner(self, ecran, camera):
        # position du bloc à l'écran = position dans le niveau - décalage de la caméra
        r = self.rect.move(-camera, 0)

        if self.genre == "brique":
            couleur = BRIQUE
        elif self.genre == "pierre":
            couleur = PIERRE
        elif self.genre == "tuyau":
            couleur = TUYAU
        elif self.utilise:
            couleur = BLOC_VIDE
        else:
            couleur = SURPRISE

        pygame.draw.rect(ecran, couleur, r)
        pygame.draw.rect(ecran, NOIR, r, 2)       # contour noir

        if self.genre == "question" and not self.utilise:
            texte = self.police.render("?", True, NOIR)
            ecran.blit(texte, texte.get_rect(center=r.center))


class Piece:
    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, 24, 30)

    def dessiner(self, ecran, camera):
        r = self.rect.move(-camera, 0)
        pygame.draw.ellipse(ecran, PIECE, r)
        pygame.draw.ellipse(ecran, NOIR, r, 2)


class Joueur:
    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, 36, 48)
        self.vitesse_y = 0
        self.au_sol = False
        self.regarde_droite = True

    def update(self, touches, niveau):
        # vitesse : on court si Maj est enfoncée
        if touches[pygame.K_LSHIFT] or touches[pygame.K_RSHIFT]:
            vitesse = VITESSE_COURSE
        else:
            vitesse = VITESSE

        # déplacement gauche / droite
        dx = 0
        if touches[pygame.K_LEFT]:
            dx = -vitesse
            self.regarde_droite = False
        if touches[pygame.K_RIGHT]:
            dx = vitesse
            self.regarde_droite = True
        self.rect.x += dx

        # collision avec les blocs (axe X)
        for bloc in niveau.blocs:
            if self.rect.colliderect(bloc.rect):
                if dx > 0:
                    self.rect.right = bloc.rect.left
                elif dx < 0:
                    self.rect.left = bloc.rect.right

        # on ne sort pas du niveau
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > LARGEUR_NIVEAU:
            self.rect.right = LARGEUR_NIVEAU

        # saut : Espace ou flèche du haut, seulement au sol
        if (touches[pygame.K_SPACE] or touches[pygame.K_UP]) and self.au_sol:
            self.vitesse_y = SAUT

        # gravité
        self.vitesse_y += GRAVITE
        if self.vitesse_y > 20:
            self.vitesse_y = 20
        descend = self.vitesse_y > 0
        self.rect.y += round(self.vitesse_y)

        # collision avec les blocs (axe Y)
        self.au_sol = False
        for bloc in niveau.blocs:
            if self.rect.colliderect(bloc.rect):
                if descend:
                    self.rect.bottom = bloc.rect.top      # on se pose sur le bloc
                    self.au_sol = True
                else:
                    self.rect.top = bloc.rect.bottom      # on se cogne la tête
                    niveau.frapper_bloc(bloc)
                self.vitesse_y = 0

        # collision avec le sol
        if self.rect.bottom >= SOL:
            self.rect.bottom = SOL
            self.vitesse_y = 0
            self.au_sol = True

        # pièces
        niveau.ramasser(self.rect)

    def dessiner(self, ecran, camera):
        r = self.rect.move(-camera, 0)
        pygame.draw.rect(ecran, ROUGE, r)
        pygame.draw.rect(ecran, BLEU, (r.x, r.y + 28, r.width, 20))     # salopette
        if self.regarde_droite:
            oeil_x = r.right - 12
        else:
            oeil_x = r.x + 6
        pygame.draw.rect(ecran, NOIR, (oeil_x, r.y + 10, 6, 6))          # oeil
        pygame.draw.rect(ecran, NOIR, r, 2)
