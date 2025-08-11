import pygame as py
import random
import sys
import os
from pygame.locals import QUIT, KEYDOWN, K_ESCAPE
import objects 
import exit_menu1


py.init()
py.font.init()
py.mixer.init()
font_size_integer = 36
font = py.font.Font(None, font_size_integer)

width_window = 800
height_window = 600
window = py.display.set_mode((width_window, height_window))
clock = py.time.Clock()
fps = 60



def main():
    global window, clock, fps, width_window, height_window
    py.display.set_caption("Cookie Clicker")
    run = True
    
    cookie_click_sound = py.mixer.Sound(f"{os.getcwd()}/resources/sounds/cookie_click.mp3")
    button_sound_click = py.mixer.Sound(f"{os.getcwd()}/resources/sounds/click_buttons.mp3")
    button_sound_click.set_volume(0.5)
    cookie_size = [200, 200]
    cookie_positions = [window.get_width() // 2 - cookie_size[0] // 2, window.get_height() // 2 - cookie_size[1] // 2]
    cookie = objects.Cookie(cookie_positions[0], cookie_positions[1], cookie_size[0], cookie_size[1], f"{os.getcwd()}/resources/images/cookie.png")
    mouse_position = py.mouse.get_pos()
    pressed = False
    current_cookie_width = cookie.rect.width
    current_cookie_height = cookie.rect.height
    current_cookie_x = cookie.rect.x
    current_cookie_y = cookie.rect.y
    change_integer = 20
    fullscreen = False
    clicks_count = 0
    clicks_count_string = f"Clicks: {clicks_count}"
    clicks_count_text = font.render(clicks_count_string, True, (255, 255, 255))
    clicks_count_rect = clicks_count_text.get_rect()
    suggestion_string = "PRESS!"
    suggestion_color = (0, 255, 0)
    suggestion_text = font.render(suggestion_string, True, suggestion_color)
    suggestion_rect = suggestion_text.get_rect()
    suggestion_rect.y = font_size_integer
    main_menu_button = objects.BackMainMenu(window.get_width() - 150, window.get_height() - 50, 150, 50, "Main Menu")
    with open(f"{os.getcwd()}/resources/texts/fullscreen.txt", "w+") as f:
            if str(f.read()) == "False":
                fullscreen = False
            elif str(f.read()) == "True":
                fullscreen = True
            else:
                fullscreen = False
    while run:
        for e in py.event.get():
            if e.type == QUIT:
                run = False
                exit_menu1.exit()
            elif e.type == KEYDOWN:
                if e.key == K_ESCAPE:
                    run = False
                    exit_menu1.exit()
            if cookie.rect.collidepoint(mouse_position):
                if e.type == py.MOUSEBUTTONDOWN:
                    if e.button == 1:
                        cookie_click_sound.play()
                        pressed = True
                        clicks_count += 1
                        clicks_count_string = f"Clicks: {clicks_count}"
                        clicks_count_text = font.render(clicks_count_string, True, (255, 255, 255))
                        clicks_count_rect = clicks_count_text.get_rect()
                        suggestion_string = "RELEASE!"
                        suggestion_color = (255, 0, 0)
                        suggestion_text = font.render(suggestion_string, True, suggestion_color)
                        suggestion_rect = suggestion_text.get_rect()
                        suggestion_rect.y = font_size_integer
                if e.type == py.MOUSEBUTTONUP:
                    if e.button == 1:
                        pressed = False
                        suggestion_string = "PRESS!"
                        suggestion_color = (0, 255, 0)
                        suggestion_text = font.render(suggestion_string, True, suggestion_color)
                        suggestion_rect = suggestion_text.get_rect()
                        suggestion_rect.y = font_size_integer
            if main_menu_button.rect.collidepoint(mouse_position):
                if e.type == py.MOUSEBUTTONDOWN and e.button == 1:
                    button_sound_click.play()
                    run = False
                    import main_menu
                    main_menu.main_menu()
            if e.type == py.KEYDOWN:
                if e.key == py.K_f:
                    if fullscreen == False:
                        fullscreen = True
                        window = py.display.set_mode((0, 0), py.FULLSCREEN)
                        cookie_size = [200, 200]
                        cookie_positions = [window.get_width() // 2 - cookie_size[0] // 2, window.get_height() // 2 - cookie_size[1] // 2]
                        cookie = objects.Cookie(cookie_positions[0], cookie_positions[1], cookie_size[0], cookie_size[1], f"{os.getcwd()}/resources/images/cookie.png")
                        main_menu_button = objects.BackMainMenu(window.get_width() - 150, window.get_height() - 50, 150, 50, "Main Menu")
                        with open(f"{os.getcwd()}/resources/texts/fullscreen.txt", "w") as f:
                            f.write("True")
                            print("Fullscreen mode enabled")
                    else:
                        fullscreen = False
                        window = py.display.set_mode((width_window, height_window))
                        cookie_size = [200, 200]
                        cookie_positions = [window.get_width() // 2 - cookie_size[0] // 2, window.get_height() // 2 - cookie_size[1] // 2]
                        cookie = objects.Cookie(cookie_positions[0], cookie_positions[1], cookie_size[0], cookie_size[1], f"{os.getcwd()}/resources/images/cookie.png")
                        main_menu_button = objects.BackMainMenu(window.get_width() - 150, window.get_height() - 50, 150, 50, "Main Menu")
                        with open(f"{os.getcwd()}/resources/texts/fullscreen.txt", "w") as f:
                            f.write("False")
                            print("Fullscreen mode disabled")
        mouse_position = py.mouse.get_pos()
        window.fill((0, 0, 0))  # Clear the screen with black
        if pressed:
            if current_cookie_width > cookie_size[0] - change_integer and current_cookie_height > cookie_size[1] - change_integer:
                current_cookie_height = cookie_size[1] - change_integer
                current_cookie_width = cookie_size[0] - change_integer
                current_cookie_x = cookie.rect.x + change_integer // 2
                current_cookie_y = cookie.rect.y + change_integer // 2
        else:
            current_cookie_height = cookie_size[1] 
            current_cookie_width = cookie_size[0] 
            current_cookie_x = cookie_positions[0]
            current_cookie_y = cookie_positions[1]
        cookie.object = py.transform.scale(cookie.image, (current_cookie_width, current_cookie_height))
        cookie.rect.width = current_cookie_width
        cookie.rect.height = current_cookie_height
        cookie.rect.x = current_cookie_x
        cookie.rect.y = current_cookie_y
        cookie.draw(window)
        window.blit(clicks_count_text, (clicks_count_rect.x, clicks_count_rect.y))
        window.blit(suggestion_text, (suggestion_rect.x, suggestion_rect.y))
        main_menu_button.draw(window)
        py.display.flip() 
        clock.tick(fps)
        
if __name__ == "__main__":
    main()
    py.quit()
    sys.exit()
            