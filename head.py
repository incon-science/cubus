import pygame
import win32api
import win32con
import win32gui
import random

pygame.init()

vec = pygame.math.Vector2

screen = pygame.display.set_mode((800, 800),pygame.NOFRAME )#,pygame.NOFRAME
done = False
fuchsia = (227, 243, 255)  # Transparency color
fuchsia = (220, 220, 220)  # Transparency color
fuchsia = (100, 100, 100)  # Transparency color

FramePerSec = pygame.time.Clock()
FPS = 60

# Create layered window
hwnd = pygame.display.get_wm_info()["window"]
win32gui.SetWindowLong(hwnd, win32con.GWL_EXSTYLE,
                       win32gui.GetWindowLong(hwnd, win32con.GWL_EXSTYLE) | win32con.WS_EX_LAYERED)
# Set window transparency color
win32gui.SetLayeredWindowAttributes(hwnd, win32api.RGB(*fuchsia), 0, win32con.LWA_COLORKEY)

nb_reproducteurs = 0

movezone = pygame.image.load("move_zone.png").convert_alpha()
jumpzone = pygame.image.load("jump_zone.png").convert_alpha()
class MoveZone(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()

        self.surf = movezone
        self.mask = pygame.mask.from_surface(self.surf)
        self.rect = self.surf.get_rect(topleft = (0,0))
class JumpZone(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()

        self.surf = jumpzone
        self.mask = pygame.mask.from_surface(self.surf)
        self.rect = self.surf.get_rect(topleft = (0,0))
movezoneobj = MoveZone()
jumpzoneobj = JumpZone()


ground_tile_foliage_dict = {
    1: pygame.image.load("city_game_tileset/ground_tile_foliage1.png").convert_alpha(),
    2: pygame.image.load("city_game_tileset/ground_tile_foliage2.png").convert_alpha(),
    3: pygame.image.load("city_game_tileset/ground_tile_porous1.png").convert_alpha(),
    4: pygame.image.load("city_game_tileset/ground_tile_porous2.png").convert_alpha(),
}

grass_dict = {
    1: pygame.image.load("city_game_tileset/grass1.png").convert_alpha(),
    2: pygame.image.load("city_game_tileset/grass2.png").convert_alpha(),
    3: pygame.image.load("city_game_tileset/grass3.png").convert_alpha(),
    4: pygame.image.load("city_game_tileset/grass4.png").convert_alpha(),
    5: pygame.image.load("city_game_tileset/grass5.png").convert_alpha(),
    6: pygame.image.load("city_game_tileset/grass6.png").convert_alpha(),
    7: pygame.image.load("city_game_tileset/grass7.png").convert_alpha(),
}

tree_dict = {
    1: pygame.image.load("city_game_tileset/tree1.png").convert_alpha(),
    2: pygame.image.load("city_game_tileset/tree2.png").convert_alpha(),
    3: pygame.image.load("city_game_tileset/tree3.png").convert_alpha(),
    4: pygame.image.load("city_game_tileset/tree4.png").convert_alpha(),
    5: pygame.image.load("city_game_tileset/tree5.png").convert_alpha(),
}


list_direction = ["left","right","up","down","up_left","up_right","down_left","down_right","stationary","stationary","stationary"]

char_group = pygame.sprite.Group()
list_char = []

ACC = 3
FRIC = -0.4

charMask = pygame.image.load("square_char/Sprites/Base Character/mask.png").convert_alpha()

jumpFX = {
    1: pygame.image.load("square_char/Sprites/Jump FX/jumpFX (1).png").convert_alpha(),
    2: pygame.image.load("square_char/Sprites/Jump FX/jumpFX (2).png").convert_alpha(),
    3: pygame.image.load("square_char/Sprites/Jump FX/jumpFX (3).png").convert_alpha(),
    4: pygame.image.load("square_char/Sprites/Jump FX/jumpFX (4).png").convert_alpha(),
    5: pygame.image.load("square_char/Sprites/Jump FX/jumpFX (5).png").convert_alpha(),
    6: pygame.image.load("square_char/Sprites/Jump FX/jumpFX (6).png").convert_alpha(),
    7: pygame.image.load("square_char/Sprites/Jump FX/jumpFX (7).png").convert_alpha(),
    8: pygame.image.load("square_char/Sprites/Jump FX/jumpFX (8).png").convert_alpha(),
}

charSheetIdle = {
    "down": {
        1: pygame.image.load("square_char/Sprites/Base Character/idle_down (1).png").convert_alpha(),
        2: pygame.image.load("square_char/Sprites/Base Character/idle_down (2).png").convert_alpha(),
        3: pygame.image.load("square_char/Sprites/Base Character/idle_down (3).png").convert_alpha(),
        4: pygame.image.load("square_char/Sprites/Base Character/idle_down (4).png").convert_alpha(),
    },
    "up": {
        1: pygame.image.load("square_char/Sprites/Base Character/idle_up (1).png").convert_alpha(),
        2: pygame.image.load("square_char/Sprites/Base Character/idle_up (2).png").convert_alpha(),
        3: pygame.image.load("square_char/Sprites/Base Character/idle_up (3).png").convert_alpha(),
        4: pygame.image.load("square_char/Sprites/Base Character/idle_up (4).png").convert_alpha(),
    },
    "right": {
        1: pygame.image.load("square_char/Sprites/Base Character/idle_right (1).png").convert_alpha(),
        2: pygame.image.load("square_char/Sprites/Base Character/idle_right (2).png").convert_alpha(),
        3: pygame.image.load("square_char/Sprites/Base Character/idle_right (3).png").convert_alpha(),
        4: pygame.image.load("square_char/Sprites/Base Character/idle_right (4).png").convert_alpha(),
    },
    "down_right": {
        1: pygame.image.load("square_char/Sprites/Base Character/idle_down_right (1).png").convert_alpha(),
        2: pygame.image.load("square_char/Sprites/Base Character/idle_down_right (2).png").convert_alpha(),
        3: pygame.image.load("square_char/Sprites/Base Character/idle_down_right (3).png").convert_alpha(),
        4: pygame.image.load("square_char/Sprites/Base Character/idle_down_right (4).png").convert_alpha(),
    },
    "up_right": {
        1: pygame.image.load("square_char/Sprites/Base Character/idle_up_right (1).png").convert_alpha(),
        2: pygame.image.load("square_char/Sprites/Base Character/idle_up_right (2).png").convert_alpha(),
        3: pygame.image.load("square_char/Sprites/Base Character/idle_up_right (3).png").convert_alpha(),
        4: pygame.image.load("square_char/Sprites/Base Character/idle_up_right (4).png").convert_alpha(),
    },
    "left": {
        1:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Base Character/idle_right (1).png").convert_alpha(), True, False),
        2:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Base Character/idle_right (2).png").convert_alpha(), True, False),
        3:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Base Character/idle_right (3).png").convert_alpha(), True, False),
        4:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Base Character/idle_right (4).png").convert_alpha(), True, False),
    },
    "down_left": {
        1:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Base Character/idle_down_right (1).png").convert_alpha(), True, False),
        2:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Base Character/idle_down_right (2).png").convert_alpha(), True, False),
        3:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Base Character/idle_down_right (3).png").convert_alpha(), True, False),
        4:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Base Character/idle_down_right (4).png").convert_alpha(), True, False),
    },
    "up_left": {
        1:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Base Character/idle_up_right (1).png").convert_alpha(), True, False),
        2:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Base Character/idle_up_right (2).png").convert_alpha(), True, False),
        3:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Base Character/idle_up_right (3).png").convert_alpha(), True, False),
        4:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Base Character/idle_up_right (4).png").convert_alpha(), True, False),
    },
}





charSheetJump = {
    "down":{
        1: pygame.image.load("square_char/Sprites/Base Character/jump_down (1).png").convert_alpha(),
        2: pygame.image.load("square_char/Sprites/Base Character/jump_down (2).png").convert_alpha(),
        3: pygame.image.load("square_char/Sprites/Base Character/jump_down (3).png").convert_alpha(),
        4: pygame.image.load("square_char/Sprites/Base Character/jump_down (4).png").convert_alpha(),
        5: pygame.image.load("square_char/Sprites/Base Character/jump_down (5).png").convert_alpha(),
        6: pygame.image.load("square_char/Sprites/Base Character/jump_down (6).png").convert_alpha(),
        7: pygame.image.load("square_char/Sprites/Base Character/jump_down (7).png").convert_alpha(),
        8: pygame.image.load("square_char/Sprites/Base Character/jump_down (8).png").convert_alpha(),
    },
    "up":{
        1: pygame.image.load("square_char/Sprites/Base Character/jump_up (1).png").convert_alpha(),
        2: pygame.image.load("square_char/Sprites/Base Character/jump_up (2).png").convert_alpha(),
        3: pygame.image.load("square_char/Sprites/Base Character/jump_up (3).png").convert_alpha(),
        4: pygame.image.load("square_char/Sprites/Base Character/jump_up (4).png").convert_alpha(),
        5: pygame.image.load("square_char/Sprites/Base Character/jump_up (5).png").convert_alpha(),
        6: pygame.image.load("square_char/Sprites/Base Character/jump_up (6).png").convert_alpha(),
        7: pygame.image.load("square_char/Sprites/Base Character/jump_up (7).png").convert_alpha(),
        8: pygame.image.load("square_char/Sprites/Base Character/jump_up (8).png").convert_alpha(),
    },
    "right":{
        1: pygame.image.load("square_char/Sprites/Base Character/jump_right (1).png").convert_alpha(),
        2: pygame.image.load("square_char/Sprites/Base Character/jump_right (2).png").convert_alpha(),
        3: pygame.image.load("square_char/Sprites/Base Character/jump_right (3).png").convert_alpha(),
        4: pygame.image.load("square_char/Sprites/Base Character/jump_right (4).png").convert_alpha(),
        5: pygame.image.load("square_char/Sprites/Base Character/jump_right (5).png").convert_alpha(),
        6: pygame.image.load("square_char/Sprites/Base Character/jump_right (6).png").convert_alpha(),
        7: pygame.image.load("square_char/Sprites/Base Character/jump_right (7).png").convert_alpha(),
        8: pygame.image.load("square_char/Sprites/Base Character/jump_right (8).png").convert_alpha(),
    },
    "down_right":{
        1: pygame.image.load("square_char/Sprites/Base Character/jump_down_right (1).png").convert_alpha(),
        2: pygame.image.load("square_char/Sprites/Base Character/jump_down_right (2).png").convert_alpha(),
        3: pygame.image.load("square_char/Sprites/Base Character/jump_down_right (3).png").convert_alpha(),
        4: pygame.image.load("square_char/Sprites/Base Character/jump_down_right (4).png").convert_alpha(),
        5: pygame.image.load("square_char/Sprites/Base Character/jump_down_right (5).png").convert_alpha(),
        6: pygame.image.load("square_char/Sprites/Base Character/jump_down_right (6).png").convert_alpha(),
        7: pygame.image.load("square_char/Sprites/Base Character/jump_down_right (7).png").convert_alpha(),
        8: pygame.image.load("square_char/Sprites/Base Character/jump_down_right (8).png").convert_alpha(),
    },
    "up_right":{
        1: pygame.image.load("square_char/Sprites/Base Character/jump_up_right (1).png").convert_alpha(),
        2: pygame.image.load("square_char/Sprites/Base Character/jump_up_right (2).png").convert_alpha(),
        3: pygame.image.load("square_char/Sprites/Base Character/jump_up_right (3).png").convert_alpha(),
        4: pygame.image.load("square_char/Sprites/Base Character/jump_up_right (4).png").convert_alpha(),
        5: pygame.image.load("square_char/Sprites/Base Character/jump_up_right (5).png").convert_alpha(),
        6: pygame.image.load("square_char/Sprites/Base Character/jump_up_right (6).png").convert_alpha(),
        7: pygame.image.load("square_char/Sprites/Base Character/jump_up_right (7).png").convert_alpha(),
        8: pygame.image.load("square_char/Sprites/Base Character/jump_up_right (8).png").convert_alpha(),
    }, 
    "left":{
        1:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Base Character/jump_right (1).png").convert_alpha(), True, False),
        2:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Base Character/jump_right (2).png").convert_alpha(), True, False),
        3:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Base Character/jump_right (3).png").convert_alpha(), True, False),
        4:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Base Character/jump_right (4).png").convert_alpha(), True, False),
        5:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Base Character/jump_right (5).png").convert_alpha(), True, False),
        6:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Base Character/jump_right (6).png").convert_alpha(), True, False),
        7:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Base Character/jump_right (7).png").convert_alpha(), True, False),
        8:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Base Character/jump_right (8).png").convert_alpha(), True, False),
    },
    "down_left":{
        1:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Base Character/jump_down_right (1).png").convert_alpha(), True, False),
        2:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Base Character/jump_down_right (2).png").convert_alpha(), True, False),
        3:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Base Character/jump_down_right (3).png").convert_alpha(), True, False),
        4:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Base Character/jump_down_right (4).png").convert_alpha(), True, False),
        5:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Base Character/jump_down_right (5).png").convert_alpha(), True, False),
        6:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Base Character/jump_down_right (6).png").convert_alpha(), True, False),
        7:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Base Character/jump_down_right (7).png").convert_alpha(), True, False),
        8:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Base Character/jump_down_right (8).png").convert_alpha(), True, False),
    },
    "up_left":{
        1:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Base Character/jump_up_right (1).png").convert_alpha(), True, False),
        2:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Base Character/jump_up_right (2).png").convert_alpha(), True, False),
        3:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Base Character/jump_up_right (3).png").convert_alpha(), True, False),
        4:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Base Character/jump_up_right (4).png").convert_alpha(), True, False),
        5:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Base Character/jump_up_right (5).png").convert_alpha(), True, False),
        6:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Base Character/jump_up_right (6).png").convert_alpha(), True, False),
        7:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Base Character/jump_up_right (7).png").convert_alpha(), True, False),
        8:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Base Character/jump_up_right (8).png").convert_alpha(), True, False),
    },
}









monsterSheetIdle = {
    "down": {
        1: pygame.image.load("square_char/Sprites/Monster/idle_down (1).png").convert_alpha(),
        2: pygame.image.load("square_char/Sprites/Monster/idle_down (2).png").convert_alpha(),
        3: pygame.image.load("square_char/Sprites/Monster/idle_down (3).png").convert_alpha(),
        4: pygame.image.load("square_char/Sprites/Monster/idle_down (4).png").convert_alpha(),
    },
    "up": {
        1: pygame.image.load("square_char/Sprites/Monster/idle_up (1).png").convert_alpha(),
        2: pygame.image.load("square_char/Sprites/Monster/idle_up (2).png").convert_alpha(),
        3: pygame.image.load("square_char/Sprites/Monster/idle_up (3).png").convert_alpha(),
        4: pygame.image.load("square_char/Sprites/Monster/idle_up (4).png").convert_alpha(),
    },
    "right": {
        1: pygame.image.load("square_char/Sprites/Monster/idle_right (1).png").convert_alpha(),
        2: pygame.image.load("square_char/Sprites/Monster/idle_right (2).png").convert_alpha(),
        3: pygame.image.load("square_char/Sprites/Monster/idle_right (3).png").convert_alpha(),
        4: pygame.image.load("square_char/Sprites/Monster/idle_right (4).png").convert_alpha(),
    },
    "down_right": {
        1: pygame.image.load("square_char/Sprites/Monster/idle_down_right (1).png").convert_alpha(),
        2: pygame.image.load("square_char/Sprites/Monster/idle_down_right (2).png").convert_alpha(),
        3: pygame.image.load("square_char/Sprites/Monster/idle_down_right (3).png").convert_alpha(),
        4: pygame.image.load("square_char/Sprites/Monster/idle_down_right (4).png").convert_alpha(),
    },
    "up_right": {
        1: pygame.image.load("square_char/Sprites/Monster/idle_up_right (1).png").convert_alpha(),
        2: pygame.image.load("square_char/Sprites/Monster/idle_up_right (2).png").convert_alpha(),
        3: pygame.image.load("square_char/Sprites/Monster/idle_up_right (3).png").convert_alpha(),
        4: pygame.image.load("square_char/Sprites/Monster/idle_up_right (4).png").convert_alpha(),
    },
    "left": {
        1:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Monster/idle_right (1).png").convert_alpha(), True, False),
        2:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Monster/idle_right (2).png").convert_alpha(), True, False),
        3:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Monster/idle_right (3).png").convert_alpha(), True, False),
        4:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Monster/idle_right (4).png").convert_alpha(), True, False),
    },
    "down_left": {
        1:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Monster/idle_down_right (1).png").convert_alpha(), True, False),
        2:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Monster/idle_down_right (2).png").convert_alpha(), True, False),
        3:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Monster/idle_down_right (3).png").convert_alpha(), True, False),
        4:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Monster/idle_down_right (4).png").convert_alpha(), True, False),
    },
    "up_left": {
        1:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Monster/idle_up_right (1).png").convert_alpha(), True, False),
        2:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Monster/idle_up_right (2).png").convert_alpha(), True, False),
        3:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Monster/idle_up_right (3).png").convert_alpha(), True, False),
        4:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Monster/idle_up_right (4).png").convert_alpha(), True, False),
    },
}





monsterSheetJump = {
    "down":{
        1: pygame.image.load("square_char/Sprites/Monster/jump_down (1).png").convert_alpha(),
        2: pygame.image.load("square_char/Sprites/Monster/jump_down (2).png").convert_alpha(),
        3: pygame.image.load("square_char/Sprites/Monster/jump_down (3).png").convert_alpha(),
        4: pygame.image.load("square_char/Sprites/Monster/jump_down (4).png").convert_alpha(),
        5: pygame.image.load("square_char/Sprites/Monster/jump_down (5).png").convert_alpha(),
        6: pygame.image.load("square_char/Sprites/Monster/jump_down (6).png").convert_alpha(),
        7: pygame.image.load("square_char/Sprites/Monster/jump_down (7).png").convert_alpha(),
        8: pygame.image.load("square_char/Sprites/Monster/jump_down (8).png").convert_alpha(),
    },
    "up":{
        1: pygame.image.load("square_char/Sprites/Monster/jump_up (1).png").convert_alpha(),
        2: pygame.image.load("square_char/Sprites/Monster/jump_up (2).png").convert_alpha(),
        3: pygame.image.load("square_char/Sprites/Monster/jump_up (3).png").convert_alpha(),
        4: pygame.image.load("square_char/Sprites/Monster/jump_up (4).png").convert_alpha(),
        5: pygame.image.load("square_char/Sprites/Monster/jump_up (5).png").convert_alpha(),
        6: pygame.image.load("square_char/Sprites/Monster/jump_up (6).png").convert_alpha(),
        7: pygame.image.load("square_char/Sprites/Monster/jump_up (7).png").convert_alpha(),
        8: pygame.image.load("square_char/Sprites/Monster/jump_up (8).png").convert_alpha(),
    },
    "right":{
        1: pygame.image.load("square_char/Sprites/Monster/jump_right (1).png").convert_alpha(),
        2: pygame.image.load("square_char/Sprites/Monster/jump_right (2).png").convert_alpha(),
        3: pygame.image.load("square_char/Sprites/Monster/jump_right (3).png").convert_alpha(),
        4: pygame.image.load("square_char/Sprites/Monster/jump_right (4).png").convert_alpha(),
        5: pygame.image.load("square_char/Sprites/Monster/jump_right (5).png").convert_alpha(),
        6: pygame.image.load("square_char/Sprites/Monster/jump_right (6).png").convert_alpha(),
        7: pygame.image.load("square_char/Sprites/Monster/jump_right (7).png").convert_alpha(),
        8: pygame.image.load("square_char/Sprites/Monster/jump_right (8).png").convert_alpha(),
    },
    "down_right":{
        1: pygame.image.load("square_char/Sprites/Monster/jump_down_right (1).png").convert_alpha(),
        2: pygame.image.load("square_char/Sprites/Monster/jump_down_right (2).png").convert_alpha(),
        3: pygame.image.load("square_char/Sprites/Monster/jump_down_right (3).png").convert_alpha(),
        4: pygame.image.load("square_char/Sprites/Monster/jump_down_right (4).png").convert_alpha(),
        5: pygame.image.load("square_char/Sprites/Monster/jump_down_right (5).png").convert_alpha(),
        6: pygame.image.load("square_char/Sprites/Monster/jump_down_right (6).png").convert_alpha(),
        7: pygame.image.load("square_char/Sprites/Monster/jump_down_right (7).png").convert_alpha(),
        8: pygame.image.load("square_char/Sprites/Monster/jump_down_right (8).png").convert_alpha(),
    },
    "up_right":{
        1: pygame.image.load("square_char/Sprites/Monster/jump_up_right (1).png").convert_alpha(),
        2: pygame.image.load("square_char/Sprites/Monster/jump_up_right (2).png").convert_alpha(),
        3: pygame.image.load("square_char/Sprites/Monster/jump_up_right (3).png").convert_alpha(),
        4: pygame.image.load("square_char/Sprites/Monster/jump_up_right (4).png").convert_alpha(),
        5: pygame.image.load("square_char/Sprites/Monster/jump_up_right (5).png").convert_alpha(),
        6: pygame.image.load("square_char/Sprites/Monster/jump_up_right (6).png").convert_alpha(),
        7: pygame.image.load("square_char/Sprites/Monster/jump_up_right (7).png").convert_alpha(),
        8: pygame.image.load("square_char/Sprites/Monster/jump_up_right (8).png").convert_alpha(),
    }, 
    "left":{
        1:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Monster/jump_right (1).png").convert_alpha(), True, False),
        2:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Monster/jump_right (2).png").convert_alpha(), True, False),
        3:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Monster/jump_right (3).png").convert_alpha(), True, False),
        4:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Monster/jump_right (4).png").convert_alpha(), True, False),
        5:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Monster/jump_right (5).png").convert_alpha(), True, False),
        6:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Monster/jump_right (6).png").convert_alpha(), True, False),
        7:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Monster/jump_right (7).png").convert_alpha(), True, False),
        8:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Monster/jump_right (8).png").convert_alpha(), True, False),
    },
    "down_left":{
        1:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Monster/jump_down_right (1).png").convert_alpha(), True, False),
        2:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Monster/jump_down_right (2).png").convert_alpha(), True, False),
        3:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Monster/jump_down_right (3).png").convert_alpha(), True, False),
        4:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Monster/jump_down_right (4).png").convert_alpha(), True, False),
        5:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Monster/jump_down_right (5).png").convert_alpha(), True, False),
        6:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Monster/jump_down_right (6).png").convert_alpha(), True, False),
        7:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Monster/jump_down_right (7).png").convert_alpha(), True, False),
        8:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Monster/jump_down_right (8).png").convert_alpha(), True, False),
    },
    "up_left":{
        1:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Monster/jump_up_right (1).png").convert_alpha(), True, False),
        2:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Monster/jump_up_right (2).png").convert_alpha(), True, False),
        3:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Monster/jump_up_right (3).png").convert_alpha(), True, False),
        4:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Monster/jump_up_right (4).png").convert_alpha(), True, False),
        5:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Monster/jump_up_right (5).png").convert_alpha(), True, False),
        6:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Monster/jump_up_right (6).png").convert_alpha(), True, False),
        7:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Monster/jump_up_right (7).png").convert_alpha(), True, False),
        8:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Monster/jump_up_right (8).png").convert_alpha(), True, False),
    },
}




skeletonSheetIdle = {
    "down": {
        1: pygame.image.load("square_char/Sprites/Skeleton/idle_down (1).png").convert_alpha(),
        2: pygame.image.load("square_char/Sprites/Skeleton/idle_down (2).png").convert_alpha(),
        3: pygame.image.load("square_char/Sprites/Skeleton/idle_down (3).png").convert_alpha(),
        4: pygame.image.load("square_char/Sprites/Skeleton/idle_down (4).png").convert_alpha(),
    },
    "up": {
        1: pygame.image.load("square_char/Sprites/Skeleton/idle_up (1).png").convert_alpha(),
        2: pygame.image.load("square_char/Sprites/Skeleton/idle_up (2).png").convert_alpha(),
        3: pygame.image.load("square_char/Sprites/Skeleton/idle_up (3).png").convert_alpha(),
        4: pygame.image.load("square_char/Sprites/Skeleton/idle_up (4).png").convert_alpha(),
    },
    "right": {
        1: pygame.image.load("square_char/Sprites/Skeleton/idle_right (1).png").convert_alpha(),
        2: pygame.image.load("square_char/Sprites/Skeleton/idle_right (2).png").convert_alpha(),
        3: pygame.image.load("square_char/Sprites/Skeleton/idle_right (3).png").convert_alpha(),
        4: pygame.image.load("square_char/Sprites/Skeleton/idle_right (4).png").convert_alpha(),
    },
    "down_right": {
        1: pygame.image.load("square_char/Sprites/Skeleton/idle_down_right (1).png").convert_alpha(),
        2: pygame.image.load("square_char/Sprites/Skeleton/idle_down_right (2).png").convert_alpha(),
        3: pygame.image.load("square_char/Sprites/Skeleton/idle_down_right (3).png").convert_alpha(),
        4: pygame.image.load("square_char/Sprites/Skeleton/idle_down_right (4).png").convert_alpha(),
    },
    "up_right": {
        1: pygame.image.load("square_char/Sprites/Skeleton/idle_up_right (1).png").convert_alpha(),
        2: pygame.image.load("square_char/Sprites/Skeleton/idle_up_right (2).png").convert_alpha(),
        3: pygame.image.load("square_char/Sprites/Skeleton/idle_up_right (3).png").convert_alpha(),
        4: pygame.image.load("square_char/Sprites/Skeleton/idle_up_right (4).png").convert_alpha(),
    },
    "left": {
        1:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Skeleton/idle_right (1).png").convert_alpha(), True, False),
        2:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Skeleton/idle_right (2).png").convert_alpha(), True, False),
        3:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Skeleton/idle_right (3).png").convert_alpha(), True, False),
        4:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Skeleton/idle_right (4).png").convert_alpha(), True, False),
    },
    "down_left": {
        1:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Skeleton/idle_down_right (1).png").convert_alpha(), True, False),
        2:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Skeleton/idle_down_right (2).png").convert_alpha(), True, False),
        3:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Skeleton/idle_down_right (3).png").convert_alpha(), True, False),
        4:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Skeleton/idle_down_right (4).png").convert_alpha(), True, False),
    },
    "up_left": {
        1:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Skeleton/idle_up_right (1).png").convert_alpha(), True, False),
        2:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Skeleton/idle_up_right (2).png").convert_alpha(), True, False),
        3:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Skeleton/idle_up_right (3).png").convert_alpha(), True, False),
        4:  pygame.transform.flip(pygame.image.load("square_char/Sprites/Skeleton/idle_up_right (4).png").convert_alpha(), True, False),
    },
}

snowflake = pygame.image.load("snowflake.png").convert_alpha()