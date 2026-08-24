from collections import deque

from game.board_factory import BoardFactory
from game.board_game import BoardGame
from models.pieces.piece_name import PieceName


class ChessGame(BoardGame):

    def __init__(self, board, p1, p2):
        super().__init__(board, deque([p1, p2]))
        self._p1 = p1
        self._p2 = p2
        BoardFactory.prepare_board_by_placing_pieces(board)

    def is_game_over(self) -> bool:
        is_white_king_dead = self._p1.get_piece(PieceName.KING).is_killed()
        is_black_king_dead = self._p2.get_piece(PieceName.KING).is_killed()
        return is_white_king_dead or is_black_king_dead

    def show_board(self) -> None:
        self.board.display()

    def _init_board(self) -> None:
        pass
