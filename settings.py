import pygame as py
import sys
import os
import objects  # make sure objects.py is in the same folder
import exit_menu2
import math

py.init()
py.font.init()
py.display.set_caption("Cookie Clicker Settings")
font = py.font.Font(None, 36)

window_size = (800, 600)
window = py.display.set_mode(window_size)
clock = py.time.Clock()
fps = 60

def settings():
    global window, clock, fps, window_size

    button_sound_click = py.mixer.Sound(f"{os.getcwd()}/resources/sounds/click_buttons.mp3")
    button_sound_click.set_volume(0.5)

    settings_button = objects.Settings_Button(window.get_width() - 50, window.get_height() - 50, 50, 50,
                                              f"{os.getcwd()}/resources/images/settings.png")
    rotation_angle = 0
    rotation_speed = 90

    volume_size = [80,80]
    volume_pos = [window.get_width()//2 - volume_size[0]//2, window.get_height()//2 - volume_size[1]//2]
    volume_button = objects.VolumeButton(volume_pos[0], volume_pos[1], volume_size[0], volume_size[1],
                                         f"{os.getcwd()}/resources/images/volume.png")

    float_amplitude = 20
    float_speed = 0.5
    timer = 0.0

    fullscreen = False
    
    with open(f"{os.getcwd()}/resources/texts/fullscreen.txt", "w+") as f:
        if str(f.read()) == "False":
            fullscreen = False
        elif str(f.read()) == "True":
            fullscreen = True
        else:
            fullscreen = False

    run = True
    while run:
        dt = clock.tick(fps) / 1000.0
        timer += dt

        for e in py.event.get():
            if e.type == py.QUIT:
                run = False
                exit_menu2.exit()
            if e.type == py.KEYDOWN and e.key == py.K_ESCAPE:
                run = False
                exit_menu2.exit()
            if e.type == py.KEYDOWN:
                if e.key == py.K_f:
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

        rotation_angle += rotation_speed * dt
        rotated = py.transform.rotate(settings_button.original_image, rotation_angle)
        scaled = py.transform.smoothscale(rotated, settings_button.display_size)
        settings_button.image = scaled
        settings_button.rect = settings_button.image.get_rect()
        settings_button.rect.bottomright = (window.get_width(), window.get_height())

        window.fill((0, 0, 0))

        # Now make the volume button float up/down over time
        offset = float_amplitude * math.sin(timer * 2 * math.pi * float_speed)
        volume_button.rect.y = int(volume_pos[1] + offset)

        settings_button.draw(window)
        volume_button.draw(window)

        if settings_button.rect.collidepoint(py.mouse.get_pos()) and py.mouse.get_pressed()[0]:
            button_sound_click.play()
            import main_menu
            main_menu.main_menu()
            run = False

        if volume_button.rect.collidepoint(py.mouse.get_pos()) and py.mouse.get_pressed()[0]:
            button_sound_click.play()
            import volume
            volume.volume()
            run = False

        py.display.flip()
