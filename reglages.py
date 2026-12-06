# reglages.py : les constantes du jeu

# Fenêtre
LARGEUR_ECRAN = 900
HAUTEUR_ECRAN = 550
FPS = 60

# Niveau
T = 48                       # taille d'un bloc en pixels
SOL = HAUTEUR_ECRAN - T      # hauteur du sol
LARGEUR_NIVEAU = 75 * T      # le niveau est plus large que l'écran

# Joueur
VITESSE = 5
VITESSE_COURSE = 9
GRAVITE = 0.8
SAUT = -16

# Couleurs (rouge, vert, bleu)
CIEL = (100, 150, 255)
HERBE = (60, 190, 60)
TERRE = (170, 100, 40)
ROUGE = (220, 30, 30)
BLEU = (30, 60, 200)
BRIQUE = (200, 80, 20)
SURPRISE = (250, 195, 45)
BLOC_VIDE = (140, 105, 75)
PIERRE = (150, 150, 165)
TUYAU = (0, 170, 0)
PIECE = (255, 205, 30)
NOIR = (0, 0, 0)
BLANC = (255, 255, 255)