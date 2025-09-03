import sys, pygame
pygame.init()

size = width, height = 680, 680     #размер окна
pygame.display.set_caption("My Game")
#pygame.display.set_icon(pygame.image.load('адрес иконки .bmp'))
clock = pygame.time.Clock()     #экземпляр класса для создания необходимой задержки
FPS = 60
screen = pygame.display.set_mode(size)      #создание графического окна

WHITE = (255, 255, 255)
BLUE = (0, 0, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)


while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            sys.exit()
        elif event.type == pygame.MOUSEBUTTONDOWN:
            print("Нажата кнопка: ", event.button)
        elif event.type == pygame.MOUSEMOTION:
            print("Позиция мыши: ", event.pos)


    clock.tick(FPS)

