from turtle import Screen

import pygame

pygame.init()

WIDTH=800
HEIGHT=800
screen=pygame.display.set_mode((WIDTH,HEIGHT))
screen.fill("light blue")

image=pygame.image.load("candy crush.jpg")
image2=pygame.image.load("ludo.png")
image3=pygame.image.load("subway surfers.png")
image4=pygame.image.load("temple run.png")

while True:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.quit
        screen.blit(image,(100,120))
        screen.blit(image2,(100,270))
        screen.blit(image3,(100,420))
        screen.blit(image4,(100,570))
        pygame.display.update()

        font=pygame.font.SysFont("Times New Roman",38)
        text=font.render("subway surfers",True,"black")
        screen.blit(text,(400,140))
        text1=font.render("candy crush",True,"black")
        screen.blit(text1,(400,290))
        text2=font.render("temple run",True,"black")
        screen.blit(text2,(400,430))
        text3=font.render("ludo",True,"black")
        screen.blit(text3,(400,590))

        if event.type==pygame.MOUSEBUTTONDOWN:
            pos=pygame.mouse.get_pos()
            pygame.draw.circle(screen,"black",pos,10,0)
        
        elif event.type==pygame.MOUSEBUTTONUP:
            pos2=pygame.mouse.get_pos()
            if pos:
                pygame.draw.line(screen,"black",pos,pos2,5)
                pygame.draw.circle(screen,"black",pos,10,0)
            

            pygame.display.update()



