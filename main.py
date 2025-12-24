from Map import *
from Tree import *
from Character import *
from Particule import ParticleSystem

map = Map()
map.generate_map()

tree = Tree(400,105)



list_char.append( Character(400,590) )
list_char.append( Character(460,590) )
nb_reproducteurs += 1
nb_reproducteurs += 1

monster = Character(250,590,chartype="monster")
list_char.append(monster)

# particle system (snow, etc.)
ps = ParticleSystem(screen.get_width(), screen.get_height())


while not done:
    # frame time
    dt = FramePerSec.tick(FPS) / 1000.0

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                done = True

    screen.fill(fuchsia)  # Transparent background

    map.display(screen)
    tree.display(screen)


    # sort characters by vertical position (depth)
    list_char.sort(key=lambda c: c.pos.y)

    for char in list_char:
        char.updateifdead()
        if not char.dead:
            char.move()
            char.try_jump()

        char.display(screen)

        if len(list_char) < 10:
            if char.try_reproduction():
                issoulachancla = Character(char.pos.x,char.pos.y)
                list_char.append( issoulachancla )

    if len(char_group) >1:
        monster.try_kill()


    # update and render particle system
    ps.update(dt)
    ps.draw(screen)

    
    pygame.display.update()