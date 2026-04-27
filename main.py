import math
import sys
import pygame

pygame.init()

window = pygame.display.set_mode((900, 700))
window.fill("black")
clock = pygame.time.Clock()

class Map:
    def __init__(self):
        self.tile_size = 64
        self.map = [
            ["1", "1", "1", "1", "1", "1", "1", "1", "1", "1", "1", "1", "1", "1"],
            ["1", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "1"],
            ["1", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "1"],
            ["1", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "1"],
            ["1", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "1"],
            ["1", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "1"],
            ["1", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "1"],
            ["1", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "1"],
            ["1", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "1"],
            ["1", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "1"],
            ["1", "1", "1", "1", "1", "1", "1", "1", "1", "1", "1", "1", "1", "1"]
        ]
        self.width = len(self.map[0])
        self.height = len(self.map)

class Player:
    def __init__(self):
        self.pos = [3.5, 5.5]
        self.map_pos = [int(self.pos[0]), int(self.pos[1])]
        self.dir = [1, 0.5]
        self.speed = 0.01
    
    def draw_player(self):
        pygame.draw.circle(window, "green", (self.pos[0] * map.tile_size, self.pos[1] * map.tile_size), 16)
        # pygame.draw.line(window, "red", (self.pos[0] * map.tile_size, self.pos[1] * map.tile_size),
        #                  ((self.pos[0] * map.tile_size) + (self.dir[0] * map.tile_size), (self.pos[1] * map.tile_size) + (self.dir[1] * map.tile_size)), 1)

    def move_player(self):
        key_pressed = pygame.key.get_pressed()
        if key_pressed[pygame.K_q]:
            self.pos[0] -= self.speed
        elif key_pressed[pygame.K_d]:
            self.pos[0] += self.speed
        elif key_pressed[pygame.K_z]:
            self.pos[1] -= self.speed
        elif key_pressed[pygame.K_s]:
            self.pos[1] += self.speed

    def calc_dir(self):
        pos = pygame.mouse.get_pos()
        row = pos[1]
        col = pos[0]

        self.dir[0] = col - (self.pos[0] * map.tile_size)
        self.dir[1] = row - (self.pos[1] * map.tile_size)

        magnitude = math.sqrt((self.dir[0] * self.dir[0]) + (self.dir[1] * self.dir[1]))

        self.dir[0] /= magnitude
        self.dir[1] /= magnitude

def dda():
    wall_hit = 0
    side = 0
    tileX = int(player.pos[0])
    tileY = int(player.pos[1])

    if player.dir[0] > 0:
        stepX = 1
    else:
        stepX = -1
    if player.dir[1] > 0:
        stepY = 1
    else:
        stepY = -1

    if player.dir[0] == 0:
        deltaDistX = 10000000
    else:
        deltaDistX = abs(1 / player.dir[0])
    if player.dir[1] == 0:
        deltaDistY = 10000000
    else:
        deltaDistY = abs(1 / player.dir[1])

    if stepX == -1:
        sideDistX = (player.pos[0] - tileX) * deltaDistX
    elif stepX == 1:
        sideDistX = (tileX + 1 - player.pos[0]) * deltaDistX
    if stepY == -1:
        sideDistY = (player.pos[1] - tileY) * deltaDistY
    elif stepY == 1:
        sideDistY = (tileY + 1 - player.pos[1]) * deltaDistY

    while wall_hit == 0:
        if sideDistX < sideDistY:
            sideDistX += deltaDistX
            tileX += stepX
            side = 0
        else:
            sideDistY += deltaDistY
            tileY += stepY
            side = 1
        if 0 <= tileX < map.width and 0 <= tileY < map.height:
            if map.map[tileY][tileX] == "1":
                wall_hit = 1
        elif 0 >= tileX >= map.width or 0 >= tileY >= map.height:
            break
    if side == 0:
        distance = sideDistX - deltaDistX
    else:
        distance = sideDistY - deltaDistY
    
    rayEndX = player.pos[0] + player.dir[0] * distance
    rayEndY = player.pos[1] + player.dir[1] * distance
             
    pygame.draw.line(window, "red", (player.pos[0] * map.tile_size, player.pos[1] * map.tile_size), (rayEndX * map.tile_size, rayEndY * map.tile_size), 10)

running = True
player = Player()
map = Map()
while running:
    window.fill("black")
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN:
            pos = pygame.mouse.get_pos()
            map.map[pos[1] // map.tile_size][pos[0] // map.tile_size] = "1"

    for i in range(map.height):
        for j in range(map.width):
            if map.map[i][j] == "1":
                pygame.draw.rect(window, "grey", (j * map.tile_size, i * map.tile_size, map.tile_size, map.tile_size))
            pygame.draw.line(window, "white", (0, j * map.tile_size), (900, j * map.tile_size), 1)
            pygame.draw.line(window, "white", (j * map.tile_size, 0), (j * map.tile_size, 900), 1)

    player.move_player()
    player.draw_player()
    player.calc_dir()
    dda()
    pygame.display.flip()

pygame.quit()