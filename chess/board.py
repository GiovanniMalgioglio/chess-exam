from typing import Optional


class ChessException(Exception):
    pass


class Piece:
    KING = "KING"
    QUEEN = "QUEEN"
    BISHOP = "BISHOP"
    KNIGHT = "KNIGHT"
    ROOK = "ROOK"
    PAWN = "PAWN"

#------------------R1-----------------
class Board:
    def __init__(self, name: str, dim: int) -> None:
        self._name = name

        #creo la scacchiera
        self._board = []
        for i in range(dim):
            row = []
            for j in range(dim):
                row.append(None)
            self._board.append(row)

    @property
    def name(self) -> str:
        return self._name

    @property
    def dim(self) -> int:
        return len(self._board) #dimensione = numero righe o colonne

    def add_piece(self, piece: Optional[str], x: int, y: int) -> None:
        try:
            self._board[x][y] = piece
        except:
            raise ChessException

    def get_piece(self, x: int, y: int) -> Optional[str]:
        try:
            return self._board[x][y]
        except:
            raise ChessException
