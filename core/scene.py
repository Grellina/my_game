import pygame

class Scene:
    def __init__(self, background):
        self.background = background
        self.objects = []

    def add_object(self, obj):
        self.objects.append(obj)

    def draw(self, screen):
        screen.bilt(self.background, (0, 0))
        for obj in self.objects:
            obj.draw(screen)

    def handle_click(self, pos):
        for obj in self.objects:
            if obj.rect.collidepoint(pos):
                return obj.on_click()
        return None