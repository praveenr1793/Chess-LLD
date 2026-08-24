from exceptions.invalid_piece_move_exception import InvalidPieceMoveException
from models.pieces.chess_piece import ChessPiece
from models.pieces.piece import Piece
from models.pieces.strategy.diagonal_movement_strategy import DiagonalMovementStrategy
from models.pieces.strategy.pawn_vertical_movement_strategy import PawnVerticalMovementStrategy


class Pawn(Piece, ChessPiece):

    def __init__(self, name, color, symbol: str):
        super().__init__(name, color, symbol)
        self.movement_strategies = [PawnVerticalMovementStrategy(self), DiagonalMovementStrategy()]

    def can_move(self, starting_cell, ending_cell, board) -> bool:
        # 1. If this is the first move then pawn can move one step or two step
        # 2. If this is not the first move then pawn can move only one step
        # 3. If diagonally we have an opposite color piece then pawn can move and kill that piece
        # 4. If diagonally we have an same color piece then pawn can't move
        # 5. If vertically we have a piece then pawn can't move
        # 6. If we have a black pawn then it can move in the negative direction of y-axis and if we have a white pawn
        # then it can move in the positive direction of y-axis
        if self._can_move(starting_cell, ending_cell, board):
            return True

        raise InvalidPieceMoveException("Invalid move for Pawn")

    def list_possible_moves(self, current_cell) -> None:
        pass
