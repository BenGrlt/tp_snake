"""
v02 : pareil mais au moins on peut sortir du programme
avec la touche 'q', ou avec la souris en fermant la fenêtre
"""

from random import randint
import pygame as pg
import random 

pg.init()
screen = pg.display.set_mode((300, 300))
clock = pg.time.Clock()

nb_tuiles_L, nb_tuiles_l = 30,30
dim_tuiles_L, dim_tuiles_l = 300/nb_tuiles_L,300/nb_tuiles_l

def damier():
    for i in range(nb_tuiles_L):
        for j in range(nb_tuiles_l):
             x, y = dim_tuiles_L*i, dim_tuiles_l*j            # les coordonnées du coin du rectangle (en pixels)

# la taille du rectangle
             width, height = dim_tuiles_L, dim_tuiles_l     # largeur et hauteur du rectangle, toujours en pixels

# on crée un objet 'Rect'
             rect = pg.Rect(x, y, width, height)

# la couleur de remplissage
             a=255*((i+j)%2)
             color = (a, a, a)        
# et on le dessine comme ceci dans l'écran virtuel
             pg.draw.rect(screen, color, rect)
             pg.display.update()


# les coordonnées du corps du serpent
snake =[[10, 15], [11, 15], [12, 15]]
direction=[1,0]
fruit=[10,10]

def print_fruit():
    x, y = fruit[0]*10, fruit[1]*10
    width, height = dim_tuiles_L, dim_tuiles_l 
    rect = pg.Rect(x, y, width, height)
    color = (255,0,0)        
    # et on le dessine comme ceci dans l'écran virtuel
    pg.draw.rect(screen, color, rect)
    pg.display.update()

def move(A):
    M=A.copy()
    for i in range(len(M)-1):
         A[i]=M[i+1].copy() 
    A[-1][0]+=1  
    for elt in A:
            x, y = elt[0]*10, elt[1]*10
            width, height = dim_tuiles_L, dim_tuiles_l 
            rect = pg.Rect(x, y, width, height)
            color = (0,255,0)        
            # et on le dessine comme ceci dans l'écran virtuel
            pg.draw.rect(screen, color, rect)
            pg.display.update() 

def move(A,direction):
    M=A.copy()
    for i in range(len(M)-1):
         A[i]=M[i+1].copy() 
    A[-1][0]+=direction[0]
    A[-1][1]+=direction[1] 
    for elt in A:
            x, y = elt[0]*10, elt[1]*10
            width, height = dim_tuiles_L, dim_tuiles_l 
            rect = pg.Rect(x, y, width, height)
            color = (0,255,0)        
            # et on le dessine comme ceci dans l'écran virtuel
            pg.draw.rect(screen, color, rect)
            pg.display.update()      
 
    
# on rajoute une condition à la boucle: si on la passe à False le programme s'arrête
running = True
while running:

    clock.tick(1)
    damier()
    print_fruit()
    move(snake,direction)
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
            elif event.key==pg.K_RIGHT:
                         if direction!=[-1,0]:
                            direction=[1,0]
            elif event.key==pg.K_LEFT:
                         if direction!=[1,0]:
                            direction=[-1,0]
            elif event.key==pg.K_UP:
                         if direction!=[0,1]:
                               direction=[0,-1]
            elif event.key==pg.K_DOWN:
                         if direction!=[0,-1]:
                               direction=[0,1]
    if snake[-1]==fruit:
          fruit[0]=random.randint(0,30)
          fruit[1]=random.randint(0,30)
          a=snake[0][0]+direction[0]
          b=snake[0][1]+direction[1]
          snake.insert(0,[a,b])
    
    # Enfin on rajoute un appel à pg.quit()
# Cet appel va permettre à Pygame de "bien s'éteindre" et éviter des bugs sous Windows
pg.quit()
