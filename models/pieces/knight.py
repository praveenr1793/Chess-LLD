from exceptions.invalid_piece_move_exception import InvalidPieceMoveException
from models.pieces.chess_piece import ChessPiece
from models.pieces.piece import Piece
from models.pieces.strategy.knight_movement_strategy import KnightMovementStrategy


class Knight(Piece, ChessPiece):

    def __init__(self, name, color, symbol: str):
        super().__init__(name, color, symbol)
        self.movement_strategies = [KnightMovementStrategy()]

    def can_move(self, starting_cell, ending_cell, board) -> bool:
        if self._can_move(starting_cell, ending_cell, board):
            return True

        raise InvalidPieceMoveException("Invalid move for King")

    def list_possible_moves(self, current_cell) -> None:
        pass
