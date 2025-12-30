import pygame
import sys

pygame.init()
WIDTH, HEIGHT = 800, 800
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Midpoint Ellipse Algorithm")

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

def plot_points(xc, yc, x, y):
    screen.set_at((xc + x, yc + y), WHITE)
    screen.set_at((xc - x, yc + y), WHITE)
    screen.set_at((xc + x, yc - y), WHITE)
    screen.set_at((xc - x, yc - y), WHITE)

def Ellipse(xc, yc, rx, ry):
    x = 0
    y = ry

    rx2 = rx * rx
    ry2 = ry * ry

    dx = 2 * ry2 * x
    dy = 2 * rx2 * y

    # Region 1
    p1 = ry2 - (rx2 * ry) + (0.25 * rx2)

    while dx < dy:
        plot_points(xc, yc, x, y)

        if p1 < 0:
            x += 1
            dx += 2 * ry2
            p1 += dx + ry2
        else:
            x += 1
            y -= 1
            dx += 2 * ry2
            dy -= 2 * rx2
            p1 += dx - dy + ry2

    # Region 2
    p2 = (ry2 * (x + 0.5) ** 2) + (rx2 * (y - 1) ** 2) - (rx2 * ry2)

    while y >= 0:
        plot_points(xc, yc, x, y)

        if p2 > 0:
            y -= 1
            dy -= 2 * rx2
            p2 += rx2 - dy
        else:
            x += 1
            y -= 1
            dx += 2 * ry2
            dy -= 2 * rx2
            p2 += dx - dy + rx2

print("Enter center (xc, yc):")
xc = int(input())
yc = int(input())

print("Enter rx and ry:")
rx = int(input())
ry = int(input())

def main():
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        screen.fill(BLACK)
        Ellipse(xc, yc, rx, ry)
        pygame.display.flip()

if __name__ == "__main__":
    main()
