from head import *

class CharacterAnimation(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__() 
        
        self.direction_animation = "down"

        self.surf = charSheetIdle["down"][1]
        self.mask = pygame.mask.from_surface(self.surf) #charMask
        self.rect = self.surf.get_rect()

        self.index_frame = 0 #that keeps track on the current index of the image list.
        self.current_frame = 0 #that keeps track on the current time or current frame since last the index switched.
        
        self.current_animation = "idle"

        self.offset = 0

    def animate(self):
        animation = ""
        if self.dead :
            animation = "dead"
        elif self.jumping :
            animation = "jump"
        else :
            animation = "idle"
        if animation != self.current_animation :
            self.index_frame = 0
            self.current_frame = 0
        self.current_animation = animation

        if self.direction != "stationary" :
            self.direction_animation = self.direction

        if self.current_animation == "dead" :
            self.deadAnimation() 
        elif self.current_animation == "jump" :
            self.jumpAnimation() 
        elif self.current_animation == "idle" :
            self.idleAnimation()

    def deadAnimation(self):
        
        if self.dead_counter >= 3000:
            # Get skeleton sprite
            skeleton_surf = skeletonSheetIdle[self.direction_animation][1]
            # Fade out over 30 frames (adjust as needed)
            fade_duration = 600
            if self.current_frame < fade_duration:
                # Calculate alpha: starts at 255, fades to 0
                alpha = int(255 * (1.0 - (self.current_frame / fade_duration)))
                
                # Create a copy and apply alpha
                self.surf = skeleton_surf.copy()
                self.surf.fill((255, 255, 255, alpha), special_flags=pygame.BLEND_RGBA_MULT)
                
                self.current_frame += 1
            else:
                # After fade completes, keep it fully transparent
                self.surf = skeleton_surf.copy()
                self.surf.fill((255, 255, 255, 0), special_flags=pygame.BLEND_RGBA_MULT)
        else:
            self.surf = skeletonSheetIdle[self.direction_animation][1]
        

    def idleAnimation(self):
        if self.type == "base":
            self.surf = charSheetIdle[self.direction_animation][self.index_frame + 1]
        else:
            self.surf = monsterSheetIdle[self.direction_animation][self.index_frame + 1]

        self.current_frame += 1
        if self.current_frame >= 6:
            self.current_frame = 0
            self.index_frame += 1
            if self.index_frame >= 4 :
                self.index_frame = 0  

    def jumpAnimation(self):
        if self.type == "base":
            self.surf = charSheetJump[self.direction_animation][self.index_frame + 1]
        else:
            self.surf = monsterSheetJump[self.direction_animation][self.index_frame + 1]

        self.current_frame += 1
        if self.current_frame >= 4:
            self.current_frame = 0
            self.index_frame += 1

            #jump mechanics
            if self.index_frame < 4 :
                self.pos.y += -10


            elif self.index_frame < 7 :
                self.pos.y += 10




            if self.index_frame >= 8 :
                self.index_frame = 0 

                #jump mechanics
                self.jumping = False 

        

    def display(self,screen):


        if self.index_frame == 0 :
            self.offset= 5
        elif self.index_frame == 1 :
            self.offset= 15
        elif self.index_frame == 2 :
            self.offset= 25
        elif self.index_frame == 3 :
            self.offset= 35
        elif self.index_frame == 4 :
            self.offset= 25
        elif self.index_frame == 5 :
            self.offset= 15
        elif self.index_frame == 6 :
            self.offset= 5
        elif self.index_frame == 7 :
            self.offset= 5


        if self.jumping :
            screen.blit(jumpFX[self.index_frame+1], (self.rect.x, self.rect.y+self.offset) )
        


        self.animate()

        '''if self.already_reproduced :
            red = (255, 0, 0, 255)
            self.surf.fill(red, special_flags=pygame.BLEND_RGBA_MIN)'''

        screen.blit(self.surf, self.rect)
        



