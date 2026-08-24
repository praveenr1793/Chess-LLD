from game.game_factory import GameFactory


def main() -> None:
    game = GameFactory.create_new_chess_game()
    game.start_game()


if __name__ == "__main__":
    main()
