from random import randint
import pygame as pg

pg.init()
longeur=600
largeur=600
screen = pg.display.set_mode((longeur, largeur))
clock = pg.time.Clock()

direction=(1,0)
snake = [(10, 15),(11, 15),(12, 15)]
# on rajoute une condition à la boucle: si on la passe à False le programme s'arrête
running = True
pomme = (0,0)
score=0

while running:

    clock.tick(score+1)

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
            elif event.key == pg.K_UP:
                if direction == (0,1): 
                    running = False
                direction=(0,-1)
            elif event.key == pg.K_DOWN:
                if direction == (0,-1): 
                    running = False
                direction=(0,1)
            elif event.key == pg.K_LEFT:
                if direction == (1,0): 
                    running = False
                direction=(-1,0)
            elif event.key == pg.K_RIGHT:
                if direction == (-1,0): 
                    running = False
                direction=(1,0)
    
    def damier():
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

    def Snake(snake):
        for i,j in snake:
            # les coordonnées de rectangle que l'on dessine
            x, y = 20*i, 20*j            # les coordonnées du coin du rectangle (en pixels)
            # la taille du rectangle
            width, height = 20, 20     # largeur et hauteur du rectangle, toujours en pixels
            # on crée un objet 'Rect'
            rect = pg.Rect(x, y, width, height)
            # la couleur de remplissage
            color = (0, 255, 0)
            # et on le dessine comme ceci dans l'écran virtuel
            pg.draw.rect(screen, color, rect)

    def mouv(d,s,p):
        dx,dy=d
        hx,hy=s[-1]
        nx = hx+dx
        ny = hy+dy
        if nx<0:
            nx=29
        elif ny<0:
            ny=29
        elif nx>29:
            nx=0
        elif ny>29:
            ny=0
        if (nx,ny) in s:
            running=False
        elif (nx,ny)==p:
            s.append((nx,ny))
            p = (randint(0,29),randint(0,29))
            score+=1
        else:
            s.append((nx,ny))
            s.pop(0)
        return s,p
    
    def Pomme(p):
        # les coordonnées de rectangle que l'on dessine
        x, y = 20*p[0], 20*p[1]          # les coordonnées du coin du rectangle (en pixels)
        # la taille du rectangle
        width, height = 20, 20     # largeur et hauteur du rectangle, toujours en pixels
        # on crée un objet 'Rect'
        rect = pg.Rect(x, y, width, height)
        # la couleur de remplissage
        color = (255, 0, 0)
        # et on le dessine comme ceci dans l'écran virtuel
        pg.draw.rect(screen, color, rect)
        
    
    
    snake,pomme=mouv(direction,snake,pomme)
    damier()
    Snake(snake)
    Pomme(pomme)
    pg.display.update()

    


# Enfin on rajoute un appel à pg.quit()
# Cet appel va permettre à Pygame de "bien s'éteindre" et éviter des bugs sous Windows
pg.quit()
print(score)