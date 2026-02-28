from .game import Game


def main() -> None:
    game = Game()
    game.run()
    game.deinit()
