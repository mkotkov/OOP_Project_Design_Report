from classes.warehouse import Warehouse
from core.game import Game
from classes.post import Post
from models.manager import Manager
from models.station import Station


def main ():
    
    game = Game(Manager(input("Yor name:")), Post(), Warehouse(), Station)
    game.start_game()

if __name__ == "__main__":
    main()

print("Tere")