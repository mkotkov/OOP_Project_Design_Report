from entities.warehouse import Warehouse
from game.game import Game
from entities.post import Post
from core.manager import Manager
from core.station import Station


def main ():
    game = Game(Manager(input("Yor name:")), Post, Warehouse(), Station)
    game.start_game()

if __name__ == "__main__":
    main()