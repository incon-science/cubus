from Tile import *

class Map:
    def __init__(self):
        self.map = []

    def generate_map(self):

        for j in range(4):
            tile_list = []

            offset = 150-j*75
            offset += 250
            
            for i in range(j+1):
                tile_list.append( Tile(i*150+offset,j*40+100) )
            self.map.append(tile_list)


        for j in range(3, 0, -1):
            tile_list = []

            offset = 0
            offset = 150-(j-1)*75
            offset += 250
            
            for i in range(j):
                tile_list.append( Tile(i*150+offset,j*-40+380) )
            self.map.append(tile_list)

    def display(self, screen):
        for tile_list in self.map:
            for tile in tile_list:
                tile.display(screen)