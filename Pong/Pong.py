import pygame
from pygame import Color
from pygame.draw import *

class Ball_Properties:
    def __init__(self,r,g,b,size):
        self.r = r
        self.g = g
        self.b = b
        self.size = size

    def getSize(self):
        return self.size

    def getColorAsObject(self):
        return Color(self.r,self.g,self.b)

class Ball(Ball_Properties):
    def __init__(self,x,y,r,g,b,size):
        super().__init__(r,g,b,size)
        self.x = x
        self.y = y

    def getPositionAsTuple(self):
        return self.x,self.y

    def draw(self):
        circle(surface=gameWindow.getScreen(),color=super().getColorAsObject(),radius=super().getSize(),center=self.getPositionAsTuple())


class Paddle:
    pass

class GameWindow:
    def __init__(self,title,width,height):
        pygame.init()
        self.screen = pygame.display.set_mode((width,height))
        pygame.display.set_caption(title)

    def drawBackgroundLayer(self):
        pygame.draw.line(surface=gameWindow.getScreen(),color=pygame.Color(211,220,230),start_pos=(gameWindow.getScreen().get_width()/2,0),
                         end_pos=(gameWindow.getScreen().get_width()/2,gameWindow.getScreen().get_height()),width=10)

    def setBackgroundColor(self,r,g,b):
        self.screen.fill((r,g,b))

    def getScreen(self):
        return self.screen

gameWindow = GameWindow("Pong",1500,800)
ball = Ball(gameWindow.getScreen().get_width()/2,gameWindow.getScreen().get_height()/2,66,152,245,15)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    gameWindow.setBackgroundColor(0,0,0)
    gameWindow.drawBackgroundLayer()
    ball.draw()

    pygame.display.flip()

pygame.quit()