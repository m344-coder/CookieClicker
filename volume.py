import pygame as py
import exit_menu4
import settings
import objects
import os

py.init()
py.font.init()
font = py.font.Font(None, 36)
py.mixer.init()

window_size = (800, 600)
window = py.display.set_mode(window_size)
clock = py.time.Clock()
fps = 60

def volume():
    settings_button = objects.Settings_Button(10, 10, 50, 50, f"{os.getcwd()}/resources/images/settings.png")
    rotation_angle = 0
    rotation_speed = 90
    timer = 0.0
    run = True
    volume_int = 1
    volume_text = font.render(f"Volume: {volume_int*100}", True, (255, 255, 255))
    fullscreen = False
    while run:
        for e in py.event.get():
            if e.type == py.QUIT:
                run = False
                exit_menu4.exit()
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
                if e.key == py.K_ESCAPE:
                    run = False
                    exit_menu4.exit()
            if settings_button.rect.collidepoint(py.mouse.get_pos()):
                if e.type == py.MOUSEBUTTONDOWN:
                    if e.button == 1: 
                        run = False
                        settings.settings()
                        
        window.fill((0, 0, 0))
        
        dt = clock.tick(fps) / 1000.0
        rotation_angle += rotation_speed * dt
        
        rotated = py.transform.rotate(settings_button.original_image, rotation_angle)
        scaled = py.transform.smoothscale(rotated, settings_button.display_size)
        settings_button.image = scaled

        # Update rect and keep bottom-right anchored
        settings_button.rect = settings_button.image.get_rect()
        settings_button.rect.bottomright = (window.get_width(), window.get_height())
        
        settings_button.draw(window)
        window.blit(volume_text, (10, 10))
        py.display.flip()
        clock.tick(fps)
    
