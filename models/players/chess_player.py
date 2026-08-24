from abc import ABC

from models.players.player import Player


class ChessPlayer(Player, ABC):

    def __init__(self, name: str, pieces: dict, board):
        super().__init__(name)
        self._pieces = pieces
        self._board = board

    def get_pieces(self) -> dict:
        return self._pieces

    def get_board(self):
        return self._board

    def get_piece(self, piece_name):
        if piece_name in self._pieces and self._pieces[piece_name].is_killed():
            del self._pieces[piece_name]  # lazy deletion

        if piece_name not in self._pieces:
            raise ValueError("Piece not found")

        return self._pieces[piece_name]
