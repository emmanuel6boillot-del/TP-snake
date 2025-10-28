"""
v02 : pareil mais au moins on peut sortir du programme
avec la touche 'q', ou avec la souris en fermant la fenêtre
"""

from random import randint
import pygame as pg

pg.init()
longeur=600
largeur=600
screen = pg.display.set_mode((longeur, largeur))
clock = pg.time.Clock()

# on rajoute une condition à la boucle: si on la passe à False le programme s'arrête
running = True
while running:

    clock.tick(1)

    # on itère sur tous les évênements qui ont eu lieu depuis le précédent appel
    # ici donc tous les évènements survenus durant la seconde précédente
    for event in pg.event.get():
        # chaque évênement à un type qui décrit la nature de l'évênement
        # un type de pg.QUIT signifie que l'on a cliqué sur la "croix" de la fenêtre
        if event.type == pg.QUIT:
            running = False
        # un type de pg.KEYDOWN signifie que l'on a appuyé une touche du clavier
        elif event.type == pg.KEYDOWN:
            # si la touche est "Q" on veut quitter le programme
            if event.key == pg.K_q:
                running = False
    c=255
    for i in range(30):
        for j in range(30):
            # les coordonnées de rectangle que l'on dessine
            x, y = 20*i, 20*j            # les coordonnées du coin du rectangle (en pixels)
            # la taille du rectangle
            width, height = 20, 20     # largeur et hauteur du rectangle, toujours en pixels
            # on crée un objet 'Rect'
            rect = pg.Rect(x, y, width, height)
            # la couleur de remplissage
            color = (c, c, c)
            c=255-c
            # et on le dessine comme ceci dans l'écran virtuel
            pg.draw.rect(screen, color, rect)
        c=255-c

        pg.display.update()


# Enfin on rajoute un appel à pg.quit()
# Cet appel va permettre à Pygame de "bien s'éteindre" et éviter des bugs sous Windows
pg.quit()