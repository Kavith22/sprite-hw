import pygame
import sys

screen=pygame.display.set_mode(size=(500,500))
pygame.display.set_caption('template')
bg=pygame.image.load('PyGame/sprite/images/spacebg.png')

class player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image=pygame.image.load('PyGame/sprite/images/shippy.png')
        self.rect=self.image.get_rect()
    def movement(self):
        pressedkeys=pygame.key.get_pressed()
        if pressedkeys[pygame.K_LEFT]:
            self.rect.x-=1
        if pressedkeys[pygame.K_RIGHT]:
            self.rect.x+=1
        if pressedkeys[pygame.K_UP]:
            self.rect.y-=1
        if pressedkeys[pygame.K_DOWN]:
            self.rect.y+=1
    
class other(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image=pygame.image.load('PyGame/sprite/images/shippy.png')
        self.rect=self.image.get_rect()
    def movement(self):
        pressedkeys=pygame.key.get_pressed()
        if pressedkeys[pygame.K_a]:
            self.rect.x-=1
        if pressedkeys[pygame.K_d]:
            self.rect.x+=1
        if pressedkeys[pygame.K_w]:
            self.rect.y-=1
        if pressedkeys[pygame.K_s]:
            self.rect.y+=1
    
players=player()
others=other()
sprite=pygame.sprite.Group()
sprite.add(players)
sprite.add(others)



while True:
    screen.blit(bg,(0,0))
    players.movement()
    others.movement()
    sprite.draw(screen)
    pygame.display.update()
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.quit()
            sys.exit()