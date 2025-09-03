import pygame

class GameObject:
    def __init__(self, image, x, y, on_click=None):
        self.image = image
        self.rect = self.image.get_rect(topleft=(x, y))
        self.on_click = on_click if on_click else lambda: None

    def draw(self, screen):
        screen.blit(self.image, self.rect.topleft)