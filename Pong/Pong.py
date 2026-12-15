import pygame
from pygame import Color
from pygame.draw import *

class Ball_Properties:
    def __init__(self,r,g,b,size):
        self.r = r
        self.g = g
        self.b = b
        self.size = size

    def getColorAsObject(self):
        return Color(self.r,self.g,self.b)

class Ball(Ball_Properties):
    def __init__(self,x,y,r,g,b,size):
        super().__init__(r,g,b,size)
        self.x = x
        self.y = y

    def getPositionAsTuple(self):
        return (self.x,self.y)

    def draw(self):
        circle(surface=gameWindow.getScreen(),color=super().getColorAsObject(),radius=super().size,center=self.getPositionAsTuple())


class Paddle:
    pass

class GameWindow:
    def __init__(self,title,width,height):
        pygame.init()
        self.screen = pygame.display.set_mode((width,height))
        pygame.display.set_caption(title)

    def setBackgroundColor(self,r,g,b):
        self.screen.fill((r,g,b))

    def getScreen(self):
        return self.screen

gameWindow = GameWindow("Pong",1500,800)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

pygame.quit()