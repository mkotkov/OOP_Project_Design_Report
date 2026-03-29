from game.game import Game
from core.manager import Manager

from entities.post import Post
from entities.warehouse import Warehouse
from entities.port import Port
from core.station import Station

from utils.label_print import label_print


def main ():
    label_print("Simulator of nothing")
    game = Game(Manager, Post, Warehouse,Port, Station)
    try:
        game.start_game()
    except (KeyboardInterrupt):
       return label_print("game finished")

if __name__ == "__main__":
    main()