import pygame
import sys
import math
# Initialize Pygame
pygame.init()

#colors
red = (255,0,0)
blue = (0,0, 255)
# Screen settings
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Base Pygame Window")
font = pygame.font.Font(None, 36)

# class point (2 points)
class point:
    def __init__(self, x, y, color):
        self.x = x
        self.y = y
        self.color = color
        self.radius = 2
        self.circle = pygame.draw.circle(screen, color, (x,y), 1)
        self.dragging = False
        self.offset_x = 0
        self.offset_y = 0
    def draw(self, surface):
        pygame.draw.circle(surface, self.color, (self.x, self.y), self.radius)

    def move(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_x, mouse_y = event.pos
            dx = mouse_x - self.x
            dy = mouse_y - self.y
            if dx * dx + dy * dy <= self.radius * self.radius:
                self.dragging = True
                self.offset_x = self.x - mouse_x
                self.offset_y = self.y - mouse_y

        elif event.type == pygame.MOUSEBUTTONUP:
            self.dragging = False

        elif event.type == pygame.MOUSEMOTION and self.dragging:
            mouse_x, mouse_y = event.pos
            self.x = mouse_x + self.offset_x
            self.y = mouse_y + self.offset_y
# circle
bpoint = point(300, 200, blue)
rpoint = point(200,300, red)
# def move()

# Colors (R, G, B)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

# Clock for FPS
clock = pygame.time.Clock()
FPS = 60
# 
# Main loop
running = True
while running:
    # Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        bpoint.move(event)
        rpoint.move(event)

    # Pythagorean thorem
    # -----------------------
    b = rpoint.x - bpoint.x
    a = rpoint.y - bpoint.y
    csqaure = a ** 2 + b ** 2
    croot = math.sqrt(csqaure)
    # Draw
    screen.fill(WHITE)  # Clear screen
    # Add drawing code here
    txt_surface = font.render(str(croot), True, BLACK)
    screen.blit(txt_surface,(WIDTH//2, 100) )
    bpoint.draw(screen)
    rpoint.draw(screen)
    pygame.display.flip()  # Update display
    clock.tick(FPS)        # Keep FPS steady

# Quit safely
pygame.quit()
sys.exit()
