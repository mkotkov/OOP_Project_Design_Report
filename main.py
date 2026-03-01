from classes.game import Game


def main ():
    name = input("Yor name:")
    start_game_session = Game()
    start_game_session.start_game(name)

if __name__ == "__main__":
    main()

print("Tere")