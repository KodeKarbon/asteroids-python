import pygame
from constants import SCREEN_WIDTH

def draw_lives(screen, font, lives):
    #text label
    text_surface = font.render("Lives:", True, (255, 255, 255))
    text_x = SCREEN_WIDTH - 220
    text_y = 12
    screen.blit(text_surface, (text_x, text_y))

    #mini ship icons
    icon_size = 10
    spacing = 22
    start_x = text_x + 90
    icon_center_y = text_y + (text_surface.get_height() / 2)

    for i in range(lives):
        center_x = start_x + (i * spacing)

        #icon faces up
        tip = pygame.Vector2(center_x, icon_center_y - icon_size)
        left = pygame.Vector2(center_x - icon_size / 2, icon_center_y + icon_size / 2)
        right = pygame.Vector2(center_x + icon_size / 2, icon_center_y + icon_size / 2)

        pygame.draw.polygon(screen, "white", [tip, left, right], 1)
