import pygame as py 
import sys
import os
import objects
import main_menu
    

py.init()
py.font.init()
font = py.font.Font(None, 36)

window_size = (800, 600)
window = py.display.set_mode(window_size)
clock = py.time.Clock()
fps = 60

def exit():
    global window, clock, fps
    run = True
    button_sound_click = py.mixer.Sound(f"{os.getcwd()}/resources/sounds/click_buttons.mp3")
    button_sound_click.set_volume(0.5)
    exit_button = objects.ExitButton(window.get_width() // 2 - 100, window.get_height() // 2 - 25, 200, 50, "Exit")
    back_button = objects.BackMainMenu(window.get_width() // 2 - 100, window.get_height() // 2 + 25, 200, 50, "Back")
    are_you_sure_text = font.render("Are you sure you want to exit?", True, (255, 255, 255))
    fullscreen = False

    with open(f"{os.getcwd()}/resources/texts/fullscreen.txt", "w+") as f:
        if str(f.read()) == "False":
            fullscreen = False
        elif str(f.read()) == "True":
            fullscreen = True
        else:
            fullscreen = False
    while run:
        for e in py.event.get():
            if exit_button.rect.collidepoint(py.mouse.get_pos()):
                if e.type == py.MOUSEBUTTONDOWN and e.button == 1:
                    button_sound_click.play()
                    run = False
                    py.quit()
                    sys.exit()
            if back_button.rect.collidepoint(py.mouse.get_pos()):
                if e.type == py.MOUSEBUTTONDOWN and e.button == 1:
                    button_sound_click.play()
                    main_menu.main_menu()
                    run = False
            if e.type == py.KEYDOWN:
                if e.key == py.K_f:
                    if fullscreen == True:
                        fullscreen = False
                        window = py.display.set_mode(window_size)
                        with open(f"{os.getcwd()}/resources/texts/fullscreen.txt", "w") as f:
                            f.write("False")
                            print("Fullscreen mode disabled")
                    else:
                        fullscreen = True
                        window = py.display.set_mode((0, 0), py.FULLSCREEN)
                        with open(f"{os.getcwd()}/resources/texts/fullscreen.txt", "w") as f:
                            f.write("True")
                            print("Fullscreen mode enabled")
        
        window.fill((0, 0, 0))  # fill the window with black
        exit_button.draw(window)
        back_button.draw(window)
        window.blit(are_you_sure_text, (window.get_width() // 2 - are_you_sure_text.get_width() // 2, window.get_height() // 2 - 100))
        py.display.flip()
        clock.tick(fps)

