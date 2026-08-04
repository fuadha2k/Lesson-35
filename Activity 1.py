import pygame,random
pygame.init()
screen = pygame.display.set_mode((800,600))
pygame.display.set_caption("My Game")
bg=pygame.image.load("bg.jpg")
bg=pygame.transform.scale(bg,(800,600))
font=pygame.font.SysFont("comicsans",70,True)
player=pygame.Rect(50,50,30,20)
enemy=pygame.Rect(random.randint(0,800),random.randint(0,600),30,20)
won=False
running=True
clock=pygame.time.Clock()
while running:
    clock.tick(60)
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False
    keys=pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        player.x-=5
    if keys[pygame.K_RIGHT]:
        player.x+=5
    if keys[pygame.K_UP]:
        player.y-=5
    if keys[pygame.K_DOWN]:
        player.y+=5
    if player.colliderect(enemy):
        won=True
    screen.blit(bg,(0,0))
    pygame.draw.rect(screen,(255,0,0),player)
    pygame.draw.rect(screen,(0,255,0),enemy)
    if won:
        text=font.render("You Won",1,(255,255,255))
        screen.blit(text,(300,300))
    pygame.display.update()
