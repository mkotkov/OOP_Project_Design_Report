from entities.warehouse import Warehouse
from game.game import Game
from entities.post import Post
from core.manager import Manager
from core.station import Station
from utils.label_print import label_print


def main ():
    label_print("Simulator of nothing")
    game = Game(Manager, Post, Warehouse(), Station)
    try:
        game.start_game()
    except (KeyboardInterrupt):
       return label_print("game finished")

if __name__ == "__main__":
    main()