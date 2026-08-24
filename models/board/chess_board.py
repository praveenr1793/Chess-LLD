from models.board.board import Board
from models.board.cell import Cell


class ChessBoard(Board):

    _rc = 8
    _cc = 8

    def __init__(self):
        self._board = []
        for i in range(self._rc):
            row = []
            for j in range(self._cc):
                row.append(Cell(i, chr(j + ord('a'))))
            self._board.append(row)

    def display(self) -> None:
        for r in range(self._rc):
            for c in range(self._cc):
                if self._board[r][c].has_piece():
                    print(self._board[r][c].get_piece().get_piece_symbol() + " | ", end="")
                else:
                    print("___ | ", end="")
            print()

    def apply_move(self, move) -> None:
        start_row = move.get_source().get_x()
        start_col = move.get_source().get_y()

        piece = self._board[start_row][ord(start_col) - ord('a')].get_piece()
        piece.make_move(move.get_source(), move.get_destination(), self)

    def set_piece(self, piece, row: int, col: str) -> None:
        self._board[row][ord(col) - ord('a')].set_piece(piece)

    def get_board(self):
        return self._board
