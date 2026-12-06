# Le projet est en 3 fichiers :
# - reglages.py : les constantes
# - elements.py : les objets (Bloc, Piece, Joueur)
# - main.py     : Niveau, Camera et Jeu
import pygame
from reglages import *
from elements import Bloc, Piece, Joueur
 
 
class Niveau:
    def __init__(self):
        self.blocs = []
        self.pieces = []
        self.score = 0
        self.construire()
 
    def poser(self, col, rang, motif):
        # Pose une rangée de blocs à la colonne col, rang blocs au-dessus du sol.
        # B = brique, ? = bloc surprise, S = pierre, espace = rien
        for i in range(len(motif)):
            x = (col + i) * T
            y = SOL - rang * T
            if motif[i] == "B":
                self.blocs.append(Bloc(x, y, T, T, "brique"))
            elif motif[i] == "?":
                self.blocs.append(Bloc(x, y, T, T, "question"))
            elif motif[i] == "S":
                self.blocs.append(Bloc(x, y, T, T, "pierre"))
 
    def escalier(self, col, n, montant):
        # Escalier de n marches (montant ou descendant)
        for i in range(n):
            if montant:
                hauteur = i + 1
            else:
                hauteur = n - i
            for j in range(hauteur):
                self.blocs.append(Bloc((col + i) * T, SOL - (j + 1) * T, T, T, "pierre"))
 
    def tuyau(self, col, hauteur):
        self.blocs.append(Bloc(col * T, SOL - hauteur * T, 2 * T, hauteur * T, "tuyau"))
 
    def ligne_de_pieces(self, col, y, n):
        for i in range(n):
            self.pieces.append(Piece((col + i) * T + 12, y))
 
    def construire(self):
        # C'est ici qu'on dessine le niveau !
        self.poser(10, 3, "B?B?B")
        self.tuyau(17, 2)
        self.tuyau(24, 3)
        self.poser(30, 3, "?")
        self.poser(32, 3, "B?B")
        self.poser(33, 6, "BBB")
        self.escalier(40, 4, True)
        self.escalier(44, 4, False)
        self.poser(52, 3, "?B?B?B?")
        self.tuyau(60, 2)
        self.poser(63, 3, "BBBB")
        self.poser(63, 6, "?")
        self.tuyau(68, 3)
        self.escalier(71, 4, True)
 
        self.ligne_de_pieces(5, SOL - 90, 3)
        self.ligne_de_pieces(16, SOL - 230, 4)
        self.ligne_de_pieces(25, SOL - 260, 3)
        self.ligne_de_pieces(36, SOL - 60, 3)
        self.ligne_de_pieces(52, SOL - 250, 7)
        self.ligne_de_pieces(64, SOL - 420, 2)
 
    def frapper_bloc(self, bloc):
        if bloc.frapper():
            self.score += 1
 
    def ramasser(self, rect_joueur):
        # On parcourt une copie de la liste car on enlève des pièces pendant la boucle
        for piece in self.pieces[:]:
            if rect_joueur.colliderect(piece.rect):
                self.pieces.remove(piece)
                self.score += 1
 
    def dessiner(self, ecran, camera):
        ecran.fill(CIEL)
        pygame.draw.rect(ecran, TERRE, (0, SOL, LARGEUR_ECRAN, HAUTEUR_ECRAN - SOL))
        pygame.draw.rect(ecran, HERBE, (0, SOL, LARGEUR_ECRAN, 10))
        for bloc in self.blocs:
            bloc.dessiner(ecran, camera)
        for piece in self.pieces:
            piece.dessiner(ecran, camera)
 
 
class Camera:
    def __init__(self):
        self.x = 0
 
    def suivre(self, joueur):
        # La caméra se centre sur le joueur, sans sortir du niveau
        self.x = joueur.rect.centerx - LARGEUR_ECRAN // 2
        if self.x < 0:
            self.x = 0
        if self.x > LARGEUR_NIVEAU - LARGEUR_ECRAN:
            self.x = LARGEUR_NIVEAU - LARGEUR_ECRAN
 
 
class Jeu:
    def __init__(self):
        pygame.init()
        self.ecran = pygame.display.set_mode((LARGEUR_ECRAN, HAUTEUR_ECRAN))
        pygame.display.set_caption("Mon Mario")
        self.horloge = pygame.time.Clock()
        self.police = pygame.font.Font(None, 40)
 
        self.niveau = Niveau()
        self.joueur = Joueur(100, 300)
        self.camera = Camera()
        self.en_cours = True
 
    def gerer_evenements(self):
        for evenement in pygame.event.get():
            if evenement.type == pygame.QUIT:
                self.en_cours = False
 
    def update(self):
        touches = pygame.key.get_pressed()
        self.joueur.update(touches, self.niveau)
        self.camera.suivre(self.joueur)
 
    def dessiner(self):
        # On dessine du fond vers l'avant : niveau, puis joueur, puis score
        self.niveau.dessiner(self.ecran, self.camera.x)
        self.joueur.dessiner(self.ecran, self.camera.x)
        texte = self.police.render("Pièces : " + str(self.niveau.score), True, BLANC)
        self.ecran.blit(texte, (15, 15))
        pygame.display.flip()
 
    def lancer(self):
        while self.en_cours:
            self.gerer_evenements()
            self.update()
            self.dessiner()
            self.horloge.tick(FPS)
        pygame.quit()
 
 
if __name__ == "__main__":
    Jeu().lancer()