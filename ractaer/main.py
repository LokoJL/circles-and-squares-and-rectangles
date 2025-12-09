import pygame
pygame.init()


screen=pygame.display.set_mode((750,750))
screen.fill("black")



class rectangle():
    def __init__(self,color,dimension):
        self.rect_surface=screen
        self.rect_color=color
        self.rect_dimesion=dimension

    def draw(self):
        self.rect_draw=pygame.draw.rect(self.rect_surface,self.rect_color,self.rect_dimesion)


greenRect=rectangle((0,255,0),(50,10,300,200))
greenRect.draw()
pygame.display.update()

redRect=rectangle((255,0,0),(500,500,200,400))
redRect.draw()
pygame.display.update()

blueSquare=rectangle((0,0,255), (500,100,150,150))
blueSquare.draw()
pygame.display.update()

class circles():
    def __init__(self,color,radius,centerpoint):
        self.circle_surface=screen
        self.circle_color=color
        self.circle_radius=radius
        self.circle_centerpoint=centerpoint

    def draw2(self):
        self.circle_draw=pygame.draw.circle(self.circle_surface,self.circle_color,self.circle_centerpoint,self.circle_radius)

purpleCircle=circles((255,0,255),300,(250,500))
purpleCircle.draw2()
pygame.display.update()


running=True
while running:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False


pygame.quit()
    