import pygame
import sys

pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Rectangle Sprites Example")

WHITE = (255, 255, 255)
RED = (255, 0, 0)
BLUE = (0, 0, 255)

RECT_SIZE = (60, 60)
rect1 = pygame.Rect(100, 100, *RECT_SIZE)  
rect2 = pygame.Rect(300, 300, *RECT_SIZE) 

SPEED = 5

clock = pygame.time.Clock()

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        rect1.x -= SPEED
    if keys[pygame.K_RIGHT]:
        rect1.x += SPEED
    if keys[pygame.K_UP]:
        rect1.y -= SPEED
    if keys[pygame.K_DOWN]:
        rect1.y += SPEED

    rect1.x = max(0, min(WIDTH - RECT_SIZE[0], rect1.x))
    rect1.y = max(0, min(HEIGHT - RECT_SIZE[1], rect1.y))

    screen.fill(WHITE)
    pygame.draw.rect(screen, RED, rect1)
    pygame.draw.rect(screen, BLUE, rect2)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()