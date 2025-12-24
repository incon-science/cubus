from CharacterAnimation import *

class Character(CharacterAnimation):
    def __init__(self,x,y,chartype="base"):
        super().__init__() 
   
        self.direction = "stationary"
        self.pos = vec((x,y))
        self.rect.midbottom = self.pos
        self.vel = vec(0,0)
        self.acc = vec(0,0)

        self.jumping = False

        self.cpt_frames_change_direction = 0

        self.type = chartype

        if chartype == "base":
            char_group.add(self)


        self.already_reproduced = False

        self.dead = False
        self.dead_counter = 0


    def move(self):
        self.acc = vec(0,0)
        
       
        if self.cpt_frames_change_direction == 0  :
            self.direction = random.choice(list_direction)

        self.cpt_frames_change_direction += 1
        if self.cpt_frames_change_direction >= 30 :
            self.cpt_frames_change_direction = 0

        if self.current_frame == 0 :
            if self.direction == "left" :
                self.acc.x = -ACC
            elif self.direction == "right" :
                self.acc.x = ACC
            elif self.direction == "up" :
                self.acc.y = -ACC
            elif self.direction == "down" :
                self.acc.y = ACC
            elif self.direction == "up_left" :
                self.acc.x = -ACC 
                self.acc.y = -ACC 
            elif self.direction == "up_right" :
                self.acc.x = ACC 
                self.acc.y = -ACC 
            elif self.direction == "down_left" :
                self.acc.x = -ACC 
                self.acc.y = ACC 
            elif self.direction == "down_right" :
                self.acc.x = ACC 
                self.acc.y = ACC 

        if self.acc.length() != 0 :
            pygame.math.Vector2.scale_to_length(self.acc, ACC)

        self.acctmp = self.acc
        self.veltmp = self.vel
        self.postmp = self.pos 

        self.acc += self.vel * FRIC
        self.vel += self.acc
        self.pos += self.vel + 0.5 * self.acc

        self.rect.midbottom = self.pos

        if not self.canMove() :
            self.pos -= self.vel + 0.5 * self.acc
            self.rect.midbottom = self.pos
            self.vel -= self.acc

    def try_jump(self):
        rand = random.randint(1,100)
        if rand == 1 and not self.jumping :
            if pygame.sprite.collide_mask(self, jumpzoneobj):
                self.jumping = True

    def canMove(self):
        if pygame.sprite.collide_mask(self, movezoneobj):
            return True
        else :
            return False
        
    def try_kill(self):
        hits =  pygame.sprite.spritecollide(self, char_group, False,collided=pygame.sprite.collide_mask)
        for hit in hits:
            hit.dead = True
            char_group.remove(hit)
        
    def try_reproduction(self):
        reproduction = False
        hits =  pygame.sprite.spritecollide(self, char_group, False,collided=pygame.sprite.collide_mask)
        if hits:
            if self.already_reproduced == False:
                for hit in hits:
                    if hit != self and hit.type == "base" and self.type == "base":
                        self.already_reproduced = True
                        reproduction = True
        
        return reproduction
    
    def updateifdead(self):
        if self.dead:
            self.dead_counter += 1
            if self.dead_counter >= 3600:
                list_char.remove(self)
    


            
            
 