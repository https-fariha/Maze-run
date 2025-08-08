import pygame
import copy
import math
from board import boards
from subprocess import call
from pygame import mixer

mixer.init()
mixer.music.load(f'images/level 2 music.mp3')
mixer.music.play(-1)

pygame.init()

width = 600
height = 650
screen = pygame.display.set_mode([width, height])
icon = pygame.image.load(f'images/intro.png')
pygame.display.set_icon(icon)
pygame.display.set_caption('Maze run')
timer = pygame.time.Clock()
fps = 60
font = pygame.font.Font('pixel.ttf', 20)
level = copy.deepcopy(boards)
colour = (64,100,60)
PI = math.pi


player_img = []
for i in range(1,5):
    player_img.append(pygame.transform.scale(pygame.image.load(f'assets/players/{i}.png'),(14, 22)))
albert_img = pygame.transform.scale(pygame.image.load(f'images/enemy.png'),(25, 25))
bob_img  = pygame.transform.scale(pygame.image.load(f'images/enemy.png'),(25, 25))
dead_img = pygame.transform.scale(pygame.image.load(f'images/eyes.PNG'),(22, 22))
vulnerable_img = pygame.transform.scale(pygame.image.load(f'images/vulnerable.PNG'),(22, 22))
#treasure_img = pygame.transform.scale(pygame.image.load(f'images/player.png'), (20, 30))

player_x = 295
player_y = 430
direction = 0
direction_command = 0
albert_x = 295
albert_y = 260
albert_direction = 0
bob_x = 300
bob_y = 260
bob_direction = 0

counter = 0
flicker = False
# r, l, u, d
valid_turns = [False, False, False, False]
PlayerSpeed = 3
score = 0
powerup = False
power_counter = 0
eaten_enemy = [False, False]
targets = [(player_x, player_y), (player_x, player_y)]
albert_dead = False
bob_dead = False
albert_box = False
bob_box = False
moving = False
enemy_speeds = [2, 2]
startup_counter = 0
lives = 3
game_over = False
game_won = False
text2 = font.render(str("TOTAL SCORE:"), True, (255, 255, 255))

#enemy class
class ENEMIES:
    def __init__(self, x_coord, y_coord, target, speed, img, direct, dead, box, id):
        self.x_pos = x_coord
        self.y_pos = y_coord
        self.center_x = self.x_pos + 14
        self.center_y = self.y_pos + 14
        self.target = target
        self.speed = speed
        self.img = img
        self.direction = direct
        self.dead = dead
        self.in_box = box
        self.id = id
        self.turns, self.in_box = self.check_collisions()
        self.rect = self.draw()

    #drawing the enemies
    def draw(self):
        if (not powerup and not self.dead) or (eaten_enemy[self.id] and powerup and not self.dead):
            screen.blit(self.img, (self.x_pos, self.y_pos))
        elif powerup and not self.dead and not eaten_enemy[self.id]:
            screen.blit(vulnerable_img, (self.x_pos, self.y_pos))
        else:
            screen.blit(dead_img, (self.x_pos, self.y_pos))
        enemy_rect = pygame.rect.Rect((self.center_x - 10, self.center_y - 10), (20, 20))
        return enemy_rect
    
    #enemy turning and collisions 
    def check_collisions(self):
        # R, L, U, D
        num1 = ((height - 50) // 32)
        num2 = (width // 30)
        num3 = 12
        self.turns = [False, False, False, False]
        if 0 < self.center_x // 30 < 29:
            if level[(self.center_y - num3) // num1][self.center_x // num2] == 9:
                self.turns[2] = True
            if level[self.center_y // num1][(self.center_x - num3) // num2] < 3 \
                    or (level[self.center_y // num1][(self.center_x - num3) // num2] == 9 and (
                    self.in_box or self.dead)):
                self.turns[1] = True
            if level[self.center_y // num1][(self.center_x + num3) // num2] < 3 \
                    or (level[self.center_y // num1][(self.center_x + num3) // num2] == 9 and (
                    self.in_box or self.dead)):
                self.turns[0] = True
            if level[(self.center_y + num3) // num1][self.center_x // num2] < 3 \
                    or (level[(self.center_y + num3) // num1][self.center_x // num2] == 9 and (
                    self.in_box or self.dead)):
                self.turns[3] = True
            if level[(self.center_y - num3) // num1][self.center_x // num2] < 3 \
                    or (level[(self.center_y - num3) // num1][self.center_x // num2] == 9 and (
                    self.in_box or self.dead)):
                self.turns[2] = True

            if self.direction == 2 or self.direction == 3:
                if 12 <= self.center_x % num2 <= 18:
                    if level[(self.center_y + num3) // num1][self.center_x // num2] < 3 \
                            or (level[(self.center_y + num3) // num1][self.center_x // num2] == 9 and (
                            self.in_box or self.dead)):
                        self.turns[3] = True
                    if level[(self.center_y - num3) // num1][self.center_x // num2] < 3 \
                            or (level[(self.center_y - num3) // num1][self.center_x // num2] == 9 and (
                            self.in_box or self.dead)):
                        self.turns[2] = True
                if 12 <= self.center_y % num1 <= 18:
                    if level[self.center_y // num1][(self.center_x - num2) // num2] < 3 \
                            or (level[self.center_y // num1][(self.center_x - num2) // num2] == 9 and (
                            self.in_box or self.dead)):
                        self.turns[1] = True
                    if level[self.center_y // num1][(self.center_x + num2) // num2] < 3 \
                            or (level[self.center_y // num1][(self.center_x + num2) // num2] == 9 and (
                            self.in_box or self.dead)):
                        self.turns[0] = True

            if self.direction == 0 or self.direction == 1:
                if 12 <= self.center_x % num2 <= 18:
                    if level[(self.center_y + num3) // num1][self.center_x // num2] < 3 \
                            or (level[(self.center_y + num3) // num1][self.center_x // num2] == 9 and (
                            self.in_box or self.dead)):
                        self.turns[3] = True
                    if level[(self.center_y - num3) // num1][self.center_x // num2] < 3 \
                            or (level[(self.center_y - num3) // num1][self.center_x // num2] == 9 and (
                            self.in_box or self.dead)):
                        self.turns[2] = True
                if 12 <= self.center_y % num1 <= 18:
                    if level[self.center_y // num1][(self.center_x - num3) // num2] < 3 \
                            or (level[self.center_y // num1][(self.center_x - num3) // num2] == 9 and (
                            self.in_box or self.dead)):
                        self.turns[1] = True
                    if level[self.center_y // num1][(self.center_x + num3) // num2] < 3 \
                            or (level[self.center_y // num1][(self.center_x + num3) // num2] == 9 and (
                            self.in_box or self.dead)):
                        self.turns[0] = True
        else:
            self.turns[0] = True
            self.turns[1] = True
        if 250 < self.x_pos < 295 and 270 < self.y_pos < 400:
            self.in_box = True
        else:
            self.in_box = False
        return self.turns, self.in_box

#moving albert
    def move_albert(self):
        # r, l, u, d
        # clyde is going to turn whenever advantageous for pursuit
        if self.direction == 0:
            if self.target[0] > self.x_pos and self.turns[0]:
                self.x_pos += self.speed
            elif not self.turns[0]:
                if self.target[1] > self.y_pos and self.turns[3]:
                    self.direction = 3
                    self.y_pos += self.speed
                elif self.target[1] < self.y_pos and self.turns[2]:
                    self.direction = 2
                    self.y_pos -= self.speed
                elif self.target[0] < self.x_pos and self.turns[1]:
                    self.direction = 1
                    self.x_pos -= self.speed
                elif self.turns[3]:
                    self.direction = 3
                    self.y_pos += self.speed
                elif self.turns[2]:
                    self.direction = 2
                    self.y_pos -= self.speed
                elif self.turns[1]:
                    self.direction = 1
                    self.x_pos -= self.speed
            elif self.turns[0]:
                if self.target[1] > self.y_pos and self.turns[3]:
                    self.direction = 3
                    self.y_pos += self.speed
                if self.target[1] < self.y_pos and self.turns[2]:
                    self.direction = 2
                    self.y_pos -= self.speed
                else:
                    self.x_pos += self.speed 
        elif self.direction == 1:
            if self.target[1] > self.y_pos and self.turns[3]:
                self.direction = 3
            elif self.target[0] < self.x_pos and self.turns[1]:
                self.x_pos -= self.speed
            elif not self.turns[1]:
                if self.target[1] > self.y_pos and self.turns[3]:
                    self.direction = 3
                    self.y_pos += self.speed
                elif self.target[1] < self.y_pos and self.turns[2]:
                    self.direction = 2
                    self.y_pos -= self.speed
                elif self.target[0] > self.x_pos and self.turns[0]:
                    self.direction = 0
                    self.x_pos += self.speed
                elif self.turns[3]:
                    self.direction = 3
                    self.y_pos += self.speed
                elif self.turns[2]:
                    self.direction = 2
                    self.y_pos -= self.speed
                elif self.turns[0]:
                    self.direction = 0
                    self.x_pos += self.speed
            elif self.turns[1]:
                if self.target[1] > self.y_pos and self.turns[3]:
                    self.direction = 3
                    self.y_pos += self.speed
                if self.target[1] < self.y_pos and self.turns[2]:
                    self.direction = 2
                    self.y_pos -= self.speed
                else:
                    self.x_pos -= self.speed
        elif self.direction == 2:
            if self.target[0] < self.x_pos and self.turns[1]:
                self.direction = 1
                self.x_pos -= self.speed
            elif self.target[1] < self.y_pos and self.turns[2]:
                self.direction = 2
                self.y_pos -= self.speed
            elif not self.turns[2]:
                if self.target[0] > self.x_pos and self.turns[0]:
                    self.direction = 0
                    self.x_pos += self.speed
                elif self.target[0] < self.x_pos and self.turns[1]:
                    self.direction = 1
                    self.x_pos -= self.speed
                elif self.target[1] > self.y_pos and self.turns[3]:
                    self.direction = 3
                    self.y_pos += self.speed
                elif self.turns[1]:
                    self.direction = 1
                    self.x_pos -= self.speed
                elif self.turns[3]:
                    self.direction = 3
                    self.y_pos += self.speed
                elif self.turns[0]:
                    self.direction = 0
                    self.x_pos += self.speed
            elif self.turns[2]:
                if self.target[0] > self.x_pos and self.turns[0]:
                    self.direction = 0
                    self.x_pos += self.speed
                elif self.target[0] < self.x_pos and self.turns[1]:
                    self.direction = 1
                    self.x_pos -= self.speed
                else:
                    self.y_pos -= self.speed
        elif self.direction == 3:
            if self.target[1] > self.y_pos and self.turns[3]:
                self.y_pos += self.speed
            elif not self.turns[3]:
                if self.target[0] > self.x_pos and self.turns[0]:
                    self.direction = 0
                    self.x_pos += self.speed
                elif self.target[0] < self.x_pos and self.turns[1]:
                    self.direction = 1
                    self.x_pos -= self.speed
                elif self.target[1] < self.y_pos and self.turns[2]:
                    self.direction = 2
                    self.y_pos -= self.speed
                elif self.turns[2]:
                    self.direction = 2
                    self.y_pos -= self.speed
                elif self.turns[1]:
                    self.direction = 1
                    self.x_pos -= self.speed
                elif self.turns[0]:
                    self.direction = 0
                    self.x_pos += self.speed
            elif self.turns[3]:
                if self.target[0] > self.x_pos and self.turns[0]:
                    self.direction = 0
                    self.x_pos += self.speed
                elif self.target[0] < self.x_pos and self.turns[1]:
                    self.direction = 1
                    self.x_pos -= self.speed
                else:
                    self.y_pos += self.speed
        
        if self.x_pos < -30:
            self.x_pos = 600
        elif self.x_pos > 600:
            self.x_pos - 30
        return self.x_pos, self.y_pos, self.direction    
    
# moving bob 
    def move_bob(self):
        # r, l, u, d
        # bob is going to turn left or right whenever advantageous, but only up or down on collision
        if self.direction == 0:
            if self.target[0] > self.x_pos and self.turns[0]:
                self.x_pos += self.speed
            elif not self.turns[0]:
                if self.target[1] > self.y_pos and self.turns[3]:
                    self.direction = 3
                    self.y_pos += self.speed
                elif self.target[1] < self.y_pos and self.turns[2]:
                    self.direction = 2
                    self.y_pos -= self.speed
                elif self.target[0] < self.x_pos and self.turns[1]:
                    self.direction = 1
                    self.x_pos -= self.speed
                elif self.turns[3]:
                    self.direction = 3
                    self.y_pos += self.speed
                elif self.turns[2]:
                    self.direction = 2
                    self.y_pos -= self.speed
                elif self.turns[1]:
                    self.direction = 1
                    self.x_pos -= self.speed
            elif self.turns[0]:
                self.x_pos += self.speed
        elif self.direction == 1:
            if self.target[1] > self.y_pos and self.turns[3]:
                self.direction = 3
            elif self.target[0] < self.x_pos and self.turns[1]:
                self.x_pos -= self.speed
            elif not self.turns[1]:
                if self.target[1] > self.y_pos and self.turns[3]:
                    self.direction = 3
                    self.y_pos += self.speed
                elif self.target[1] < self.y_pos and self.turns[2]:
                    self.direction = 2
                    self.y_pos -= self.speed
                elif self.target[0] > self.x_pos and self.turns[0]:
                    self.direction = 0
                    self.x_pos += self.speed
                elif self.turns[3]:
                    self.direction = 3
                    self.y_pos += self.speed
                elif self.turns[2]:
                    self.direction = 2
                    self.y_pos -= self.speed
                elif self.turns[0]:
                    self.direction = 0
                    self.x_pos += self.speed
            elif self.turns[1]:
                self.x_pos -= self.speed
        elif self.direction == 2:
            if self.target[0] < self.x_pos and self.turns[1]:
                self.direction = 1
                self.x_pos -= self.speed
            elif self.target[1] < self.y_pos and self.turns[2]:
                self.direction = 2
                self.y_pos -= self.speed
            elif not self.turns[2]:
                if self.target[0] > self.x_pos and self.turns[0]:
                    self.direction = 0
                    self.x_pos += self.speed
                elif self.target[0] < self.x_pos and self.turns[1]:
                    self.direction = 1
                    self.x_pos -= self.speed
                elif self.target[1] > self.y_pos and self.turns[3]:
                    self.direction = 3
                    self.y_pos += self.speed
                elif self.turns[1]:
                    self.direction = 1
                    self.x_pos -= self.speed
                elif self.turns[3]:
                    self.direction = 3
                    self.y_pos += self.speed
                elif self.turns[0]:
                    self.direction = 0
                    self.x_pos += self.speed
            elif self.turns[2]:
                if self.target[0] > self.x_pos and self.turns[0]:
                    self.direction = 0
                    self.x_pos += self.speed
                elif self.target[0] < self.x_pos and self.turns[1]:
                    self.direction = 1
                    self.x_pos -= self.speed
                else:
                    self.y_pos -= self.speed
        elif self.direction == 3:
            if self.target[1] > self.y_pos and self.turns[3]:
                self.y_pos += self.speed
            elif not self.turns[3]:
                if self.target[0] > self.x_pos and self.turns[0]:
                    self.direction = 0
                    self.x_pos += self.speed
                elif self.target[0] < self.x_pos and self.turns[1]:
                    self.direction = 1
                    self.x_pos -= self.speed
                elif self.target[1] < self.y_pos and self.turns[2]:
                    self.direction = 2
                    self.y_pos -= self.speed
                elif self.turns[2]:
                    self.direction = 2
                    self.y_pos -= self.speed
                elif self.turns[1]:
                    self.direction = 1
                    self.x_pos -= self.speed
                elif self.turns[0]:
                    self.direction = 0
                    self.x_pos += self.speed
            elif self.turns[3]:
                if self.target[0] > self.x_pos and self.turns[0]:
                    self.direction = 0
                    self.x_pos += self.speed
                elif self.target[0] < self.x_pos and self.turns[1]:
                    self.direction = 1
                    self.x_pos -= self.speed
                else:
                    self.y_pos += self.speed
        if self.x_pos < -30:
            self.x_pos = 600
        elif self.x_pos > 600:
            self.x_pos - 30
        return self.x_pos, self.y_pos, self.direction

#drawing miscallaneous features - lives, score, game over/ game won screens 
def draw_misc():
    score_text = font.render(f'Score: {score}', True, 'white')
    screen.blit(score_text, (10, 620))
    if powerup:
        pygame.draw.circle(screen, colour, (150, 630), 7)
    for i in range(lives):
        screen.blit(pygame.transform.scale(player_img[0], (27, 43)), (470 + i * 40, 600))
    if game_over:
        game_screen = pygame.image.load (f'images/game_lost.png')
        screen.blit (game_screen, (0,0))
        pygame.draw.rect(screen, colour, [120, 120, 260, 40], 1, 1)
        white = (255, 255, 255)
        text = font.render(str(score), True, (255, 255, 255))
        screen.blit(text, (220, 127))
        text = font.render(str(score), True, (255, 255, 255))
        screen.blit(text, (540, 620))
        screen.blit(text2, (380,620))
        mixer.music.stop()

    if game_won:
        game_won_screen = pygame.image.load (f'images/level_complete.jpg')
        screen.blit (game_won_screen, (0,0))
        text = font.render(str(score), True, (255, 255, 255))
        screen.blit(text, (540, 620))
        screen.blit(text2, (380,620))
        mixer.music.stop()

def open():
    call(["python", "main game.py"])
        
        
    
# checking player collisions 
def check_collisions(scor, power, power_count, eaten_ghosts):
    num1 = (height - 50) // 32
    num2 = width // 30
    if 0 < player_x < 570:
        if level[center_y // num1][center_x // num2] == 1:
            level[center_y // num1][center_x // num2] = 0
            scor += 10
        if level[center_y // num1][center_x // num2] == 2:
            level[center_y // num1][center_x // num2] = 0
            scor += 50
            power = True
            power_count = 0
            eaten_ghosts = [False, False]
    return scor, power, power_count, eaten_ghosts

# drawing the board and defining what each number represents 
def draw_board():
    num1 = ((height - 50) // 32)
    num2 = (width // 30)
    for i in range(len(level)):
        for j in range(len(level[i])):
            if level[i][j] == 1:
                pygame.draw.circle(screen, 'white', (j * num2 + (0.5 * num2), i * num1 + (0.5 * num1)), 2)
            if level[i][j] == 2 and not flicker:
                pygame.draw.circle(screen, 'white', (j * num2 + (0.5 * num2), i * num1 + (0.5 * num1)), 4)
            if level[i][j] == 3:
                pygame.draw.line(screen, colour, (j * num2 + (0.5 * num2), i * num1),
                                 (j * num2 + (0.5 * num2), i * num1 + num1), 3)
            if level[i][j] == 4:
                pygame.draw.line(screen, colour, (j * num2, i * num1 + (0.5 * num1)),
                                 (j * num2 + num2, i * num1 + (0.5 * num1)), 3)
            if level[i][j] == 5:
                pygame.draw.arc(screen, colour, [(j * num2 - (num2 * 0.4)) - 2, (i * num1 + (0.5 * num1)), num2, num1],
                                0, PI / 2, 3)
            if level[i][j] == 6:
                pygame.draw.arc(screen, colour,
                                [(j * num2 + (num2 * 0.5)), (i * num1 + (0.5 * num1)), num2, num1], PI / 2, PI, 3)
            if level[i][j] == 7:
                pygame.draw.arc(screen, colour, [(j * num2 + (num2 * 0.5)), (i * num1 - (0.4 * num1)), num2, num1], PI,
                                3 * PI / 2, 3)
            if level[i][j] == 8:
                pygame.draw.arc(screen, colour,
                                [(j * num2 - (num2 * 0.4)) - 2, (i * num1 - (0.4 * num1)), num2, num1], 3 * PI / 2,
                                2 * PI, 3)
            if level[i][j] == 9:
                pygame.draw.line(screen, 'white', (j * num2, i * num1 + (0.5 * num1)),
                                 (j * num2 + num2, i * num1 + (0.5 * num1)), 3)

# draw the player and turn it in the direction it is going in 
def draw_player():
    # 0-RIGHT, 1-LEFT, 2-UP, 3-DOWN
    if direction == 0:
        screen.blit(player_img[counter // 10], (player_x, player_y))
    elif direction == 1:
        screen.blit(pygame.transform.flip(player_img[counter // 10], True, False), (player_x, player_y))
    elif direction == 2:
        screen.blit(pygame.transform.rotate(player_img[counter // 10], 90), (player_x, player_y))
    elif direction == 3:
        screen.blit(pygame.transform.rotate(player_img[counter // 10], 270), (player_x, player_y))

# checking the player position
def check_position(centerx, centery):
    turns = [False, False, False, False]
    num1 = (height - 50) // 32
    num2 = (width // 30)
    num3 = 7
    # check collisions based on center x and center y of player +/- fudge number
    if centerx // 30 < 29:
        if direction == 0:
            if level[centery // num1][(centerx - num3) // num2] < 3:
                turns[1] = True
        if direction == 1:
            if level[centery // num1][(centerx + num3) // num2] < 3:
                turns[0] = True
        if direction == 2:
            if level[(centery + num3) // num1][centerx // num2] < 3:
                turns[3] = True
        if direction == 3:
            if level[(centery - num3) // num1][centerx // num2] < 3:
                turns[2] = True

        if direction == 2 or direction == 3:
            if 12 <= centerx % num2 <=17:
                if level[(centery + num3) // num1][centerx // num2] < 3:
                    turns[3] = True
                if level[(centery - num3) // num1][centerx // num2] < 3:
                    turns[2] = True
            if 12 <= centery % num1 <=17:
                if level[centery // num1][(centerx - num2) // num2] < 3:
                    turns[1] = True
                if level[centery // num1][(centerx + num2) // num2] < 3:
                    turns[0] = True
        if direction == 0 or direction == 1:
            if 12 <= centerx % num2 <=17:
                if level[(centery + num1) // num1][centerx // num2] < 3:
                    turns[3] = True
                if level[(centery - num1) // num1][centerx // num2] < 3:
                    turns[2] = True
            if 12 <= centery % num1 <= 17:
                if level[centery // num1][(centerx - num3) // num2] < 3:
                    turns[1] = True
                if level[centery // num1][(centerx + num3) // num2] < 3:
                    turns[0] = True
    else:
        turns[0] = True
        turns[1] = True

    return turns

# moving player based on whether they can turn or not
def move_player(playx, playy):
    if direction == 0 and valid_turns[0]:
        playx += PlayerSpeed
    elif direction == 1 and valid_turns[1]:
        playx -= PlayerSpeed
    if direction == 2 and valid_turns[2]:
        playy -= PlayerSpeed 
    elif direction == 3 and valid_turns[3]:
        playy += PlayerSpeed
    return playx, playy

# setting the enemies target locations 
def get_targets(alb_x, alb_y, bo_x, bo_y):
    if player_x < 295:
        runaway_x = 600
    else:
        runaway_x = 0
    if player_y < 295:
        runaway_y = 600
    else:
        runaway_y = 0
    return_target = (265, 260)
    if powerup:
        if not albert_dead and not eaten_enemy[0]:
            alb_target = (runaway_x, runaway_y)
        elif not albert_dead and eaten_enemy[0]:
            if 300 < alb_x < 530 and 300 < alb_y < 500:
                alb_target = (300, 100)
            else:
                alb_target = (player_x, player_y)
        else:
            alb_target = return_target
        if not bob_dead and not eaten_enemy[1]:
            bo_target = (runaway_x, player_y)
        elif not bob_dead and eaten_enemy[1]:
            if 340 < bo_x < 530 and 300 < bo_y < 500:
                bo_target = (400, 100)
            else:
                bo_target = (player_x, player_y)
        else:
            bo_target = return_target
        
    else:
        if not albert_dead:
            if 340 < alb_x < 560 and 300 < alb_y < 500:
                alb_target = (400, 100)
            else:
                alb_target = (player_x, player_y)
        else:
            alb_target = return_target
        if not bob_dead:
            if 340 < bo_x < 560 and 300 < bo_y < 500:
                bo_target = (400, 100)
            else:
                bo_target = (player_x, player_y)
        else:
            bo_target = return_target
    return [alb_target, bo_target]

run = True
while run:
    timer.tick(fps)
    if counter < 25:
        counter += 1
        if counter > 3:
            flicker = False
    else:
        counter = 0
        flicker = True 
    if powerup and power_counter < 600:
        power_counter += 1
    elif powerup and power_counter >= 600:
        power_counter = 0
        powerup = False
        eaten_enemy = [False, False]
    if startup_counter < 100 and not game_over and not game_won:
        moving = False
        startup_counter += 1
    else:
        moving = True 

    bg = pygame.image.load (f'images/level 2 bg.jpg')
    screen.blit (bg, (0,0))

    draw_board()
    center_x = player_x +12
    center_y = player_y + 14

    if powerup:
        enemy_speeds = [2, 2]
    else:
        enemy_speeds = [2, 2]
    if albert_dead:
        enemy_speeds[0] = 2
    if bob_dead:
        enemy_speeds[1] = 2

    game_won = True
    for i in range(len(level)):
        if 1 in level[i] or 2 in level[i]:
            game_won = False
    
    circle = (140, 186, 137)
    player_circle = pygame.draw.circle(screen, circle, (center_x, center_y), 13, 1)
    draw_player()
    draw_misc()
    targets = get_targets(albert_x, albert_y, bob_x, bob_y)
    albert = ENEMIES(albert_x, albert_y, targets[0], enemy_speeds[0], albert_img, albert_direction, albert_dead, albert_box, 0)
    bob = ENEMIES(bob_x, bob_y, targets[1], enemy_speeds[1], bob_img, bob_direction, bob_dead, bob_box, 1)
    
    
    valid_turns = check_position(center_x,center_y)
    if moving:
        player_x, player_y = move_player(player_x, player_y)
        if not bob_dead and not bob.in_box:
            bob_x, bob_y, bob_direction = bob.move_albert()
        else:
            bob_x, bob_y, bob_direction = bob.move_bob()
            
        albert_x, albert_y, albert_direction = albert.move_albert()
        bob_x, bob_y, bob_direction = bob.move_albert()
    score, powerup, power_counter, eaten_enemy = check_collisions(score, powerup, power_counter, eaten_enemy)


    #resetting the game after events 
    if not powerup:
        if (player_circle.colliderect(albert.rect) and not albert_dead) or \
                (player_circle.colliderect(bob.rect) and not bob_dead):
            if lives > 0:
                powerup = False
                power_counter = 0
                lives -= 1
                startup_counter = 0
                player_x = 295
                player_y = 430
                direction = 0
                direction_command = 0
                albert_x = 265
                albert_y = 260
                albert_direction = 0
                bob_x = 280
                bob_y = 260
                bob_direction = 2
                eaten_enemy = [False, False]
                albert_dead = False
                bob_dead = False
            else:
                game_over = True
                moving = False
                startup_counter = 0

    if powerup and player_circle.colliderect(albert.rect) and eaten_enemy[0] and not albert.dead:
        if lives > 0:
            powerup = False
            power_counter = 0
            lives -= 1
            startup_counter = 0
            player_x = 295
            player_y = 430
            direction = 0
            direction_command = 0
            albert_x = 265
            albert_y = 260
            albert_direction = 0
            bob_x = 280
            bob_y = 260
            bob_direction = 2
            eaten_enemy = [False, False]
            albert_dead = False
            bob_dead = False
        else:
            game_over = True
            moving = False
            startup_counter = 0
    if powerup and player_circle.colliderect(bob.rect) and eaten_enemy[1] and not bob.dead:
        if lives > 0:
            powerup = False
            power_counter = 0
            lives -= 1
            startup_counter = 0
            player_x = 295
            player_y = 430
            direction = 0
            direction_command = 0
            albert_x = 265
            albert_y = 260
            albert_direction = 0
            bob_x = 280
            bob_y = 260
            bob_direction = 2
            eaten_enemy = [False, False]
            albert_dead = False
            bob_dead = False
        else:
            game_over = True
            moving = False
            startup_counter = 0
            
    
    if powerup and player_circle.colliderect(albert.rect) and not albert.dead and not eaten_enemy[0]:
        albert_dead = True
        eaten_enemy[0] = True
        score += (2 ** eaten_enemy.count(True)) * 100
    if powerup and player_circle.colliderect(bob.rect) and not bob.dead and not eaten_enemy[1]:
        bob_dead = True
        eaten_enemy[1] = True
        score += (2 ** eaten_enemy.count(True)) * 100
    


    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RIGHT:
                direction_command = 0
            if event.key == pygame.K_LEFT:
                direction_command = 1
            if event.key == pygame.K_UP:
                direction_command = 2
            if event.key == pygame.K_DOWN:
                direction_command = 3
            if event.key == pygame.K_SPACE and (game_over or game_won):
                open()
                

        if event.type == pygame.KEYUP:
            if event.key == pygame.K_RIGHT and direction_command == 0:
                direction_command = direction
            if event.key == pygame.K_LEFT and direction_command == 1:
                direction_command = direction
            if event.key == pygame.K_UP and direction_command == 2:
                direction_command = direction
            if event.key == pygame.K_DOWN and direction_command == 3:
                direction_command = direction

    if direction_command == 0 and valid_turns[0]:
        direction = 0
    if direction_command == 1 and valid_turns[1]:
        direction = 1
    if direction_command == 2 and valid_turns[2]:
        direction = 2
    if direction_command == 3 and valid_turns[3]:
        direction = 3

            
        if player_x > 600:
            player_x = -47
        elif player_x < -50:
            player_x = 597

    pygame.display.flip()
pygame.quit()