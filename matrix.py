import pygame
import random
import sys

pygame.init()

WIDTH = 800
HEIGHT = 600
FONT_SIZE = 17
SPEED = 5

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Матрица")
font = pygame.font.SysFont("consolas", FONT_SIZE)

columns = WIDTH // FONT_SIZE

drops = [random.randint(0, HEIGHT) for _ in range(columns * 8)]
symbols ="01"

clock = pygame.time.Clock()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()


    screen.fill((0, 15, 0))

    for i in range(len(drops)):

        char = random.choice(symbols)

        if drops[i] > 0:
            for tail in range(1, 6):
                if drops[i] - tail >=0:
                    tail_text = font.render(random.choice(symbols), True, (0, 100, 0))
                    screen.blit(tail_text, (i * FONT_SIZE, (drops[i] - tail) * FONT_SIZE))

            head_text = font.render(char, True, (150, 255, 150))
            x = i * FONT_SIZE
            y = drops[i] * FONT_SIZE
            screen.blit(head_text, (x, y))

        drops[i] += 1
        if drops[i] * FONT_SIZE > HEIGHT and random.random() > 0.95:
            drops[i] = 0

    pygame.display.flip()
    clock.tick(30)
