import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT

def draw_hud(screen, font, score, lives, player):
    #score, top left
    score_surf = font.render(f"Score: {score}", True, (255, 255, 255))
    screen.blit(score_surf, (15, 12))

    #lives and ship icons, top right
    lives_label =  font.render("Lives:", True, (255, 255, 255))
    text_x = SCREEN_WIDTH - 220
    text_y = 12
    screen.blit(lives_label, (text_x, text_y))

    icon_size = 10
    spacing = 22
    start_x = text_x + 90
    center_y = text_y + (lives_label.get_height() / 2)

    for i in range(lives):
        cx = start_x + (i * spacing)
        tip = pygame.Vector2(cx, center_y - icon_size)
        left = pygame.Vector2(cx - icon_size / 2, center_y + icon_size / 2)
        right = pygame.Vector2(cx + icon_size / 2, center_y + icon_size / 2)
        pygame.draw.polygon(screen, "white", [tip, left, right], 1)

    #bomb counter, top left below score
    bombs_text = f"Bombs [B]: {player.bombs_remaining}"
    bombs_surf = font.render(bombs_text, True, (255, 80, 80))
    screen.blit(bombs_surf, (15, 45))

    #shield status, top left below bombs
    shield_color = (0, 255, 200) if player.has_shield else (100, 100, 100)
    shield_status = "ONLINE" if player.has_shield else "OFFLINE"
    shield_surf = font.render(f"Shield: {shield_status}", True, shield_color)
    screen.blit(shield_surf, (15, 78))

    #weapon tray, bottom left
    weapons_x = 15
    weapons_y = SCREEN_HEIGHT - 35

    current_wpn = player.get_current_weapon()
    weapon_strings = []

    for w in ["standard", "rapid", "shotgun"]:
        if w in player.unlocked_weapons:
            if w == current_wpn:
                weapon_strings.append(f"[{w.upper()}]") #active weapon
            else:
                weapon_strings.append(w.capitalize())
        else:
            weapon_strings.append("---") #locked slot

    tray_text = "Weapons [X]: " + " ".join(weapon_strings)
    tray_surf = font.render(tray_text, True, (200, 220, 255))
    screen.blit(tray_surf, (weapons_x, weapons_y))

def draw_menu(screen, font_large, font_small):
    title = font_large.render("ASTEROIDS", True, (255, 255, 255))
    start_prompt = font_small.render("Press [ENTER] to Launch", True, (0, 255, 200))
    quit_prompt = font_small.render("Press [ESC] to Quit", True, (180, 180, 180))

    #center horizontally
    screen.blit(title, (SCREEN_WIDTH/ 2 - title.get_width() / 2, SCREEN_HEIGHT / 3))
    screen.blit(start_prompt, (SCREEN_WIDTH / 2 - start_prompt.get_width() / 2, SCREEN_HEIGHT / 2))
    screen.blit(quit_prompt, (SCREEN_WIDTH / 2 - quit_prompt.get_width() / 2, SCREEN_HEIGHT / 2 + 50))

def draw_game_over(screen, font_large, font_small, final_score):
    title = font_large.render("GAME OVER", True, (255, 60, 60))
    score_text = font_small.render(f"Final Score: {final_score}", True, (255, 255, 255))
    retry = font_small.render("Press [R] to Try Again", True, (0, 255, 200))
    menu = font_small.render("Press [M] for Main Menu", True, (200, 200, 255))
    quit_prompt = font_small.render("Press [ESC] to Quit", True, (180, 180, 180))

    cx = SCREEN_WIDTH / 2
    screen.blit(title, (cx - title.get_width() / 2, SCREEN_HEIGHT / 4))
    screen.blit(score_text, (cx - score_text.get_width() / 2, SCREEN_HEIGHT / 4 + 80))
    screen.blit(retry, (cx - retry.get_width() / 2, SCREEN_HEIGHT / 2 + 30))
    screen.blit(menu, (cx - menu.get_width() / 2, SCREEN_HEIGHT / 2 + 70))
    screen.blit(quit_prompt, (cx - quit_prompt.get_width() / 2, SCREEN_HEIGHT / 2 + 110))
