# Find/Use Mouse Position in Pygame
import pygame
from subprocess import call
import sys
import subprocess

pygame.init()

width = 500
height = 500
fps = 60
timer = pygame.time.Clock()
screen = pygame.display.set_mode([width, height])
pygame.display.set_caption('Menu')
main_menu = False
icon = pygame.image.load(f'images/intro.png')
pygame.display.set_icon(icon)
font = pygame.font.Font('pixel.ttf', 24)
menu_command = 0
button_colour = (148, 186, 151)
menu_colour = (169, 193, 163)
button_pressed = False

def Open():
    subprocess.Popen([sys.executable, "level1.py"])

class Button:
    def __init__(self, txt, pos):
        self.text = txt
        self.pos = pos
        self.button = pygame.rect.Rect((self.pos[0], self.pos[1]), (260, 40))

    def draw(self):
        pygame.draw.rect(screen, menu_colour, self.button, 0, 5)
        pygame.draw.rect(screen, menu_colour, [self.pos[0], self.pos[1], 260, 40], 1, 1)
        text2 = font.render(self.text, True, 'black')
        screen.blit(text2, (self.pos[0] + 15, self.pos[1] + 7))

    def check_clicked(self):
        if self.button.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0]:
            return True
        else:
            return False


def draw_menu():
    command = -1
    pygame.draw.rect(screen, button_colour, [100, 100, 300, 300])
    pygame.draw.rect(screen, button_colour, [120, 120, 260, 40], 0, 1)
    pygame.draw.rect(screen, button_colour, [120, 120, 260, 40], 1, 1)
    txt = font.render('Menu', True, 'black')
    screen.blit(txt, (220, 127))
    # menu exit button
    menu = Button('Exit Menu', (120, 350))
    menu.draw()
    button1 = Button('Play Game', (120, 180))
    button1.draw()
    button2 = Button('Instructions', (120, 240))
    button2.draw()

    if menu.check_clicked():
        command = 0
    if button1.check_clicked():
        command = 1
        Open()
    else:
        button_pressed = False
    if button2.check_clicked():
        background = pygame.image.load (f'images/instructions.png')
        screen.blit (background, (0,0))
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                command = 0
            
                

    return command


def draw_game():
    menu_btn = Button('Main Menu', (230, 450))
    menu_btn.draw()
    menu = menu_btn.check_clicked()
    return menu


run = True
while run:
    background = pygame.image.load (f'images/intro.png')
    screen.blit (background, (0,0))
    
    timer.tick(fps)
    if main_menu:
        menu_command = draw_menu()
        if menu_command != -1:
            main_menu = False
    else:
        main_menu = draw_game()
        

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

    pygame.display.flip()
pygame.quit()