from models.helpers.color import Color
from models.pieces.pawn import Pawn
from models.pieces.piece_name import PieceName
from models.pieces.rook import Rook


class BoardFactory:

    white_pieces: dict = None
    black_pieces: dict = None

    @staticmethod
    def prepare_white_pieces() -> dict:
        BoardFactory.white_pieces = BoardFactory.get_pieces(Color.WHITE)
        return BoardFactory.white_pieces

    @staticmethod
    def prepare_black_pieces() -> dict:
        BoardFactory.black_pieces = BoardFactory.get_pieces(Color.BLACK)
        return BoardFactory.black_pieces

    @staticmethod
    def prepare_board_by_placing_pieces(board) -> None:
        if BoardFactory.white_pieces is None or BoardFactory.black_pieces is None:
            raise RuntimeError("Pieces not initialized")

        BoardFactory._place_pawns(board, BoardFactory.white_pieces, Color.WHITE)  # place white pawns
        BoardFactory._place_pawns(board, BoardFactory.black_pieces, Color.BLACK)  # place black pawns
        BoardFactory._place_rooks(board, BoardFactory.white_pieces, Color.WHITE)  # place white rooks
        BoardFactory._place_rooks(board, BoardFactory.black_pieces, Color.BLACK)  # place black rooks
        BoardFactory._place_bishops(board, BoardFactory.white_pieces, Color.WHITE)  # place white bishops
        BoardFactory._place_bishops(board, BoardFactory.black_pieces, Color.BLACK)  # place black bishops
        BoardFactory._place_queen(board, BoardFactory.white_pieces, Color.WHITE)  # place white queen
        BoardFactory._place_queen(board, BoardFactory.black_pieces, Color.BLACK)  # place black queen
        BoardFactory._place_king(board, BoardFactory.white_pieces, Color.WHITE)  # place white king
        BoardFactory._place_king(board, BoardFactory.black_pieces, Color.BLACK)  # place black king
        BoardFactory._place_knights(board, BoardFactory.white_pieces, Color.WHITE)  # place white knights
        BoardFactory._place_knights(board, BoardFactory.black_pieces, Color.BLACK)  # place black knights

    @staticmethod
    def _place_pawns(board, color_pieces: dict, color: Color) -> None:
        row = 1 if color == Color.WHITE else 6
        pawns = [PieceName.PAWN1, PieceName.PAWN2, PieceName.PAWN3, PieceName.PAWN4,
                 PieceName.PAWN5, PieceName.PAWN6, PieceName.PAWN7, PieceName.PAWN8]
        for col in range(8):
            board.set_piece(color_pieces[pawns[col]], row, chr(ord('a') + col))

    @staticmethod
    def _place_rooks(board, color_pieces: dict, color: Color) -> None:
        row = 0 if color == Color.WHITE else 7
        board.set_piece(color_pieces[PieceName.ROOK1], row, 'a')
        board.set_piece(color_pieces[PieceName.ROOK2], row, 'h')

    @staticmethod
    def _place_bishops(board, color_pieces: dict, color: Color) -> None:
        row = 0 if color == Color.WHITE else 7
        board.set_piece(color_pieces[PieceName.BISHOP1], row, 'c')
        board.set_piece(color_pieces[PieceName.BISHOP2], row, 'f')

    @staticmethod
    def _place_queen(board, color_pieces: dict, color: Color) -> None:
        row = 0 if color == Color.WHITE else 7
        board.set_piece(color_pieces[PieceName.QUEEN], row, 'd')

    @staticmethod
    def _place_king(board, color_pieces: dict, color: Color) -> None:
        row = 0 if color == Color.WHITE else 7
        board.set_piece(color_pieces[PieceName.KING], row, 'e')

    @staticmethod
    def _place_knights(board, color_pieces: dict, color: Color) -> None:
        row = 0 if color == Color.WHITE else 7
        board.set_piece(color_pieces[PieceName.KNIGHT1], row, 'b')
        board.set_piece(color_pieces[PieceName.KNIGHT2], row, 'g')

    @staticmethod
    def get_pieces(color: Color) -> dict:
        pieces = {}

        # Add all the pieces to the map
        pieces[PieceName.PAWN1] = Pawn(PieceName.PAWN1, color, color.name[0] + "P1")
        pieces[PieceName.PAWN2] = Pawn(PieceName.PAWN1, color, color.name[0] + "P2")
        pieces[PieceName.PAWN3] = Pawn(PieceName.PAWN1, color, color.name[0] + "P3")
        pieces[PieceName.PAWN4] = Pawn(PieceName.PAWN1, color, color.name[0] + "P4")
        pieces[PieceName.PAWN5] = Pawn(PieceName.PAWN1, color, color.name[0] + "P5")
        pieces[PieceName.PAWN6] = Pawn(PieceName.PAWN1, color, color.name[0] + "P6")
        pieces[PieceName.PAWN7] = Pawn(PieceName.PAWN1, color, color.name[0] + "P7")
        pieces[PieceName.PAWN8] = Pawn(PieceName.PAWN1, color, color.name[0] + "P8")
        pieces[PieceName.ROOK1] = Rook(PieceName.ROOK1, color, color.name[0] + "R1")
        pieces[PieceName.ROOK2] = Rook(PieceName.ROOK2, color, color.name[0] + "R2")
        pieces[PieceName.KNIGHT1] = Pawn(PieceName.KNIGHT1, color, color.name[0] + "N1")
        pieces[PieceName.KNIGHT2] = Pawn(PieceName.KNIGHT2, color, color.name[0] + "N2")
        pieces[PieceName.BISHOP1] = Pawn(PieceName.BISHOP1, color, color.name[0] + "B1")
        pieces[PieceName.BISHOP2] = Pawn(PieceName.BISHOP2, color, color.name[0] + "B2")
        pieces[PieceName.QUEEN] = Pawn(PieceName.QUEEN, color, color.name[0] + "Q1")
        pieces[PieceName.KING] = Pawn(PieceName.KING, color, color.name[0] + "K1")

        return pieces
