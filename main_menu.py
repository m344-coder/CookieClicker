import pygame as py
import sys
import os
import math
import objects
import game
import exit_menu3
import settings

py.init()
py.font.init()
py.mixer.init()

window_size = (800, 600)
window = py.display.set_mode(window_size)
clock = py.time.Clock()
fps = 60
pos_ms = 0
py.mixer.music.load(f"{os.getcwd()}/resources/sounds/bg_music.mp3")
py.mixer.music.play(-1)

def main_menu():
    global window, clock, fps, pos_ms
    py.display.set_caption("Main Menu")

    button_sound_click = py.mixer.Sound(f"{os.getcwd()}/resources/sounds/click_buttons.mp3")
    button_sound_click.set_volume(0.5)
    base_x = window.get_width() // 2 - 200 // 2
    base_y = window.get_height() // 2 - 50 // 2
    start_button = objects.Start_Button(base_x, base_y, 200, 50, "Start Game")

    float_amplitude = 20
    float_speed = 0.5

    settings_button = objects.Settings_Button(10, 10, 50, 50, f"{os.getcwd()}/resources/images/settings.png")
    rotation_angle = 0
    rotation_speed = 90

    timer = 0.0
    running = True

    fullscreen = False

    with open(f"{os.getcwd()}/resources/texts/fullscreen.txt", "r") as f:
        if str(f.read()) == "False":
            fullscreen = False
        elif str(f.read()) == "True":
            fullscreen = True
        else:
            fullscreen = False

    while running:
        dt = clock.tick(fps) / 1000.0
        timer += dt

        for event in py.event.get():
            if event.type == py.QUIT:
                pos_ms = py.mixer.music.get_pos()//1000
                running = False
                exit_menu3.exit()
                
            if event.type == py.KEYDOWN:
                if event.key == py.K_f:
                    if fullscreen == False:
                        fullscreen = True
                        window = py.display.set_mode((0, 0), py.FULLSCREEN)
                        with open(f"{os.getcwd()}/resources/texts/fullscreen.txt", "w") as f:
                            f.write("True")
                            print("Fullscreen mode enabled")
                    else:
                        fullscreen = False
                        window = py.display.set_mode(window_size)
                        with open(f"{os.getcwd()}/resources/texts/fullscreen.txt", "w") as f:
                            f.write("False")
                            print("Fullscreen mode disabled")
                if event.key == py.K_ESCAPE:
                    pos_ms = py.mixer.music.get_pos()//1000
                    running = False
                    exit_menu3.exit()

            if event.type == py.MOUSEBUTTONDOWN and event.button == 1:
                if start_button.rect.collidepoint(py.mouse.get_pos()):
                    button_sound_click.play()
                    if hasattr(game, "main"):
                        game.main()
                    running = False

        offset = float_amplitude * math.sin(math.pi * float_speed * timer)
        start_button.rect.y = int(base_y + offset)

        rotation_angle = (rotation_angle + rotation_speed * dt) % 360
        rotated = py.transform.rotate(settings_button.original_image, rotation_angle)
        scaled = py.transform.smoothscale(rotated, settings_button.display_size)
        settings_button.image = scaled
        settings_button.rect = settings_button.image.get_rect(topleft=(10, 10))

        if settings_button.rect.collidepoint(py.mouse.get_pos()):
            if py.mouse.get_pressed()[0]:
                button_sound_click.play()
                settings.settings()
                running = False

        window.fill((0, 0, 0))
        start_button.draw(window)
        settings_button.draw(window)
        py.display.flip()

if __name__ == "__main__":
    main_menu()
