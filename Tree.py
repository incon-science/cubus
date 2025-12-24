from head import *

class Tree(pygame.sprite.Sprite):
    def __init__(self,x,y):
        super().__init__()

        self.x = x
        self.y = y
        
        self.type = random.randint(1,5)

        self.surf = tree_dict[self.type]
        self.rect = self.surf.get_rect(center = (x,y))


    def display(self,screen):
        screen.blit(self.surf, self.rect)