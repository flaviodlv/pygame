import pygame,sys

pygame.init()


screen_width = 500
screen_height = 500
screen = pygame.display.set_mode((screen_width,screen_height))
clock = pygame.time.Clock()
pygame.display.set_caption("Pacman")

wall = pygame.Rect(5, 5, 20, 200)
wall2 = pygame.Rect(5, 250, 20, 100)
blue = pygame.Color('blue')


while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    pygame.draw.rect(screen, blue, wall)
    pygame.draw.rect(screen,blue,wall2)
    clock.tick(60)
    pygame.display.flip()