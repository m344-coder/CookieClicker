# objects.py
import pygame as py




class Cookie:
    def __init__(self, x, y, width, height, image_path):
        self.image = py.image.load(image_path).convert_alpha()
        self.object = py.transform.scale(self.image, (width, height))
        self.rect = self.object.get_rect()
        self.rect.x = x
        self.rect.y = y
        
    def draw(self, surface):
        surface.blit(self.object, self.rect)
        
class Start_Button:
    def __init__(self, x, y, width, height, text):
        self.rect = py.Rect(int(x), int(y), int(width), int(height))
        self.text = str(text)
        # create a font once
        self.font = py.font.Font(None, 36)
        # pre-render the text surface
        self.text_surface = self.font.render(self.text, True, (255, 255, 255))
        # to center the text on the button, get its rect
        self.text_rect = self.text_surface.get_rect(center=self.rect.center)

    def draw(self, surface):
        # draw a background rectangle for the button
        color = (70, 130, 180)
        # update text_rect center in case the button moved
        mouse_pos = py.mouse.get_pos()
        if self.rect.collidepoint(mouse_pos):
            color = (50, 130, 180)
            for e in py.event.get():
                if e.type == py.MOUSEBUTTONDOWN and e.button == 1:
                    color = (100, 149, 237)
        else:
            color = (70, 130, 180)
        self.text_rect = self.text_surface.get_rect(center=self.rect.center)
        py.draw.rect(surface, color, self.rect, border_radius=8)
        surface.blit(self.text_surface, self.text_rect)

class Settings_Button:
    def __init__(self, x, y, width, height, image_path):
        self.large_size = (width * 2, height * 2)
        self.original_image = py.image.load(image_path)
        self.original_image = py.transform.scale(self.original_image, self.large_size)
        self.image = self.original_image.copy()
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.display_size = (width, height)

    def draw(self, surface):
        surface.blit(self.image, self.rect)
        
class BackMainMenu:
    def __init__(self, x, y, width, height, text):
        self.rect = py.Rect(int(x), int(y), int(width), int(height))
        self.text = str(text)
        # create a font once
        self.font = py.font.Font(None, 36)
        # pre-render the text surface
        self.text_surface = self.font.render(self.text, True, (255, 255, 255))
        # to center the text on the button, get its rect
        self.text_rect = self.text_surface.get_rect(center=self.rect.center)

    def draw(self, surface):
        # draw a background rectangle for the button
        color = (70, 130, 180)
        # update text_rect center in case the button moved
        mouse_pos = py.mouse.get_pos()
        if self.rect.collidepoint(mouse_pos):
            color = (50, 130, 180)
            for e in py.event.get():
                if e.type == py.MOUSEBUTTONDOWN and e.button == 1:
                    color = (100, 149, 237)
        else:
            color = (70, 130, 180)
        self.text_rect = self.text_surface.get_rect(center=self.rect.center)
        py.draw.rect(surface, color, self.rect, border_radius=8)
        surface.blit(self.text_surface, self.text_rect)

class ExitButton:
    def __init__(self, x, y, width, height, text):
        self.rect = py.Rect(int(x), int(y), int(width), int(height))
        self.text = str(text)
        self.font = py.font.Font(None, 36)  
        self.text_surface = self.font.render(self.text, True, (255, 255, 255))
        self.text_rect = self.text_surface.get_rect(center=self.rect.center)

    def draw(self, surface):
        color = (180, 70, 100)
        mouse_pos = py.mouse.get_pos()
        if self.rect.collidepoint(mouse_pos):
            color = (150, 50, 100)
            for e in py.event.get():
                if e.type == py.MOUSEBUTTONDOWN and e.button == 1:
                    color = (180, 50, 100)
        else:
            color = (180, 70, 100)
        self.text_rect = self.text_surface.get_rect(center=self.rect.center)
        py.draw.rect(surface, color, self.rect, border_radius=8)
        surface.blit(self.text_surface, self.text_rect)


class VolumeButton:
    def __init__(self, x, y, width, height, image_path):
        self.rect = py.Rect(int(x), int(y), int(width), int(height))
        self.image = py.image.load(image_path).convert_alpha()
        self.image = py.transform.scale(self.image, (width, height))
        self.new_img = self.image.copy()
        self.display_size = (width, height)
    def draw(self, surface):
        surface.blit(self.image, self.rect)