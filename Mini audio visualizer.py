import random, time

#clcoding
try:
    import pygame; pygame.init()
    screen = pygame.display.set_mode((400,200))
    while True:
        screen.fill((0,0,0))
        for i in range(40):
            h = random.randint(1,150)
            pygame.draw.rect(screen, (0,255,0), (i*10,200-h,8,h))
        pygame.display.flip(); time.sleep(0.05)
except Exception as e:
    print("Requires pygame", "-", e)