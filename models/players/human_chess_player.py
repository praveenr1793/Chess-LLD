from models.pieces.move import Move
from models.players.chess_player import ChessPlayer


class HumanChessPlayer(ChessPlayer):

    def __init__(self, name: str, pieces: dict, board):
        super().__init__(name, pieces, board)

    def make_move(self) -> Move:
        # 1. Display the current state of the board
        self.get_board().display()

        # 2. Take the input of which cell user wants to select and then move piece from that cell
        print("Enter the row and column of the piece you want to move: ")
        row, col = input().split()
        row = int(row)
        col = col[0]

        # 3. Check if there is any piece present or not ?
        if not self.get_board().get_board()[row][ord(col) - ord('a')].has_piece():
            raise RuntimeError("No piece found at this location")

        # 4. Take input for destination
        print("Enter the row and column of the destination: ")
        dest_row, dest_col = input().split()
        dest_row = int(dest_row)
        dest_col = dest_col[0]

        # 5. check if we can move or not ?
        piece_to_move = self.get_board().get_board()[row][ord(col) - ord('a')].get_piece()
        if not piece_to_move.can_move(self.get_board().get_board()[row][ord(col) - ord('a')],
                                       self.get_board().get_board()[dest_row][ord(dest_col) - ord('a')],
                                       self.get_board()):
            raise RuntimeError("Invalid move")

        # 6. Prepare the move object
        return Move(self.get_board().get_board()[row][ord(col) - ord('a')],
                    self.get_board().get_board()[dest_row][ord(dest_col) - ord('a')])
