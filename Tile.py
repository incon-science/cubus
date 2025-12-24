from head import *

class Tile(pygame.sprite.Sprite):
    def __init__(self,x,y):
        super().__init__()

        self.x = x
        self.y = y
        
        self.type = random.randint(1,4)

        self.surf = ground_tile_foliage_dict[self.type]
        self.rect = self.surf.get_rect(center = (x,y))


        grass_chance = random.randint(1,4)
        if grass_chance == 1:
            self.grassNumb = random.randint(4,5)
        else:
            self.grassNumb = 0



    def display(self,screen):
        screen.blit(self.surf, self.rect)
        if self.grassNumb > 0:
            screen.blit(grass_dict[self.grassNumb], self.rect)