from game.board_factory import BoardFactory
from models.helpers.color import Color
from models.players.human_chess_player import HumanChessPlayer


class PlayerFactory:

    @staticmethod
    def create_player(name: str, color: Color, board):
        pieces = BoardFactory.prepare_white_pieces() if color == Color.WHITE else BoardFactory.prepare_black_pieces()
        return HumanChessPlayer(name, pieces, board)
