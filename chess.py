"""Simple chess engine with piece movement validation."""


class Piece:
    """Base class for chess pieces."""

    def __init__(self, color):
        if color not in ("white", "black"):
            raise ValueError("Color must be 'white' or 'black'")
        self.color = color

    def valid_moves(self, position, board):
        """Return list of valid (row, col) positions this piece can move to."""
        raise NotImplementedError


class Rook(Piece):
    """Rook moves any number of squares along a rank or file."""

    def valid_moves(self, position, board):
        row, col = position
        moves = []
        # Four directions: up, down, left, right
        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            r, c = row + dr, col + dc
            while 0 <= r < 8 and 0 <= c < 8:
                target = board.get((r, c))
                if target is None:
                    moves.append((r, c))
                elif target.color != self.color:
                    moves.append((r, c))
                    break
                else:
                    break
                r += dr
                c += dc
        return moves


class Bishop(Piece):
    """Bishop moves any number of squares diagonally."""

    def valid_moves(self, position, board):
        row, col = position
        moves = []
        for dr, dc in [(-1, -1), (-1, 1), (1, -1), (1, 1)]:
            r, c = row + dr, col + dc
            while 0 <= r < 8 and 0 <= c < 8:
                target = board.get((r, c))
                if target is None:
                    moves.append((r, c))
                elif target.color != self.color:
                    moves.append((r, c))
                    break
                else:
                    break
                r += dr
                c += dc
        return moves


class Knight(Piece):
    """Knight moves in an L-shape."""

    def valid_moves(self, position, board):
        row, col = position
        moves = []
        for dr, dc in [
            (-2, -1), (-2, 1), (-1, -2), (-1, 2),
            (1, -2), (1, 2), (2, -1), (2, 1),
        ]:
            r, c = row + dr, col + dc
            if 0 <= r < 8 and 0 <= c < 8:
                target = board.get((r, c))
                if target is None or target.color != self.color:
                    moves.append((r, c))
        return moves


class Queen(Piece):
    """Queen moves like a rook and bishop combined."""

    def valid_moves(self, position, board):
        row, col = position
        moves = []
        for dr, dc in [
            (-1, 0), (1, 0), (0, -1), (0, 1),
            (-1, -1), (-1, 1), (1, -1), (1, 1),
        ]:
            r, c = row + dr, col + dc
            while 0 <= r < 8 and 0 <= c < 8:
                target = board.get((r, c))
                if target is None:
                    moves.append((r, c))
                elif target.color != self.color:
                    moves.append((r, c))
                    break
                else:
                    break
                r += dr
                c += dc
        return moves


class King(Piece):
    """King moves one square in any direction."""

    def valid_moves(self, position, board):
        row, col = position
        moves = []
        for dr in (-1, 0, 1):
            for dc in (-1, 0, 1):
                if dr == 0 and dc == 0:
                    continue
                r, c = row + dr, col + dc
                if 0 <= r < 8 and 0 <= c < 8:
                    target = board.get((r, c))
                    if target is None or target.color != self.color:
                        moves.append((r, c))
        return moves


class Pawn(Piece):
    """Pawn moves forward one square, or two from the starting rank."""

    def valid_moves(self, position, board):
        row, col = position
        moves = []
        direction = -1 if self.color == "white" else 1
        start_row = 6 if self.color == "white" else 1

        # Forward one
        r = row + direction
        if 0 <= r < 8 and board.get((r, col)) is None:
            moves.append((r, col))
            # Forward two from start
            r2 = row + 2 * direction
            if row == start_row and board.get((r2, col)) is None:
                moves.append((r2, col))

        # Diagonal captures
        for dc in (-1, 1):
            r, c = row + direction, col + dc
            if 0 <= r < 8 and 0 <= c < 8:
                target = board.get((r, c))
                if target is not None and target.color != self.color:
                    moves.append((r, c))

        return moves


class Board:
    """Chess board that tracks piece positions and validates moves."""

    def __init__(self):
        self.squares = {}
        self._setup()

    def _setup(self):
        """Place pieces in standard starting positions."""
        order = [Rook, Knight, Bishop, Queen, King, Bishop, Knight, Rook]
        for col, cls in enumerate(order):
            self.squares[(0, col)] = cls("black")
            self.squares[(7, col)] = cls("white")
        for col in range(8):
            self.squares[(1, col)] = Pawn("black")
            self.squares[(6, col)] = Pawn("white")

    def get(self, position):
        return self.squares.get(position)

    def move(self, src, dst):
        """Move piece from src to dst if valid. Returns True on success."""
        piece = self.squares.get(src)
        if piece is None:
            raise ValueError(f"No piece at {src}")
        if dst not in piece.valid_moves(src, self):
            raise ValueError(
                f"Invalid move for {type(piece).__name__} from {src} to {dst}"
            )
        self.squares[dst] = piece
        del self.squares[src]
        return True

    def display(self):
        """Return a string representation of the board."""
        symbols = {
            ("Rook", "white"): "R", ("Rook", "black"): "r",
            ("Knight", "white"): "N", ("Knight", "black"): "n",
            ("Bishop", "white"): "B", ("Bishop", "black"): "b",
            ("Queen", "white"): "Q", ("Queen", "black"): "q",
            ("King", "white"): "K", ("King", "black"): "k",
            ("Pawn", "white"): "P", ("Pawn", "black"): "p",
        }
        lines = []
        for row in range(8):
            cells = []
            for col in range(8):
                piece = self.squares.get((row, col))
                if piece is None:
                    cells.append(".")
                else:
                    cells.append(symbols[(type(piece).__name__, piece.color)])
            lines.append(" ".join(cells))
        return "\n".join(lines)
