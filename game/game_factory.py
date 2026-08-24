from game.chess_game import ChessGame
from models.board.chess_board import ChessBoard
from models.helpers.color import Color
from models.players.player_factory import PlayerFactory


class GameFactory:

    @staticmethod
    def create_new_chess_game() -> ChessGame:
        b = ChessBoard()
        p1 = PlayerFactory.create_player("Alice", Color.WHITE, b)
        p2 = PlayerFactory.create_player("Bob", Color.BLACK, b)
        return ChessGame(b, p1, p2)
