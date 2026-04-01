"""Tests for chess piece movement, focusing on the Rook."""

from chess import Board, Rook, Knight, Bishop, Pawn, Queen, King


def test_rook_moves_on_empty_board():
    """Rook on an empty board should reach all squares on its rank and file."""
    board = {}
    rook = Rook("white")
    moves = rook.valid_moves((3, 3), board)
    # 7 squares along the row + 7 along the column = 14
    assert len(moves) == 14
    # All moves share either row or column with origin
    for r, c in moves:
        assert r == 3 or c == 3


def test_rook_blocked_by_friendly():
    """Rook cannot move through or capture friendly pieces."""
    rook = Rook("white")
    board = {(3, 5): Pawn("white")}
    moves = rook.valid_moves((3, 3), board)
    # Should not include (3,5) or beyond
    assert (3, 5) not in moves
    assert (3, 6) not in moves
    assert (3, 7) not in moves
    # But (3,4) is fine
    assert (3, 4) in moves


def test_rook_captures_enemy():
    """Rook can capture an enemy piece but stops there."""
    rook = Rook("white")
    board = {(3, 5): Pawn("black")}
    moves = rook.valid_moves((3, 3), board)
    assert (3, 5) in moves   # can capture
    assert (3, 6) not in moves  # blocked after capture


def test_rook_corner():
    """Rook in corner should have 14 moves on empty board."""
    rook = Rook("black")
    moves = rook.valid_moves((0, 0), {})
    assert len(moves) == 14


def test_rook_initial_position_blocked():
    """Rook at starting position is blocked by own pieces."""
    b = Board()
    rook_moves = b.squares[(7, 0)].valid_moves((7, 0), b)
    # White rook at a1 (7,0) is completely boxed in at game start
    assert len(rook_moves) == 0


def test_rook_move_on_board():
    """Test moving a rook on the board object."""
    b = Board()
    # Clear the path for white rook at (7, 0)
    del b.squares[(6, 0)]  # remove pawn
    del b.squares[(7, 1)]  # remove knight
    moves = b.squares[(7, 0)].valid_moves((7, 0), b)
    assert (6, 0) in moves  # can go forward
    assert (5, 0) in moves
    b.move((7, 0), (5, 0))
    assert isinstance(b.get((5, 0)), Rook)
    assert b.get((7, 0)) is None


def test_board_setup():
    """Board should start with 32 pieces."""
    b = Board()
    assert len(b.squares) == 32


def test_board_display():
    """Board display should show all pieces."""
    b = Board()
    display = b.display()
    lines = display.strip().split("\n")
    assert len(lines) == 8
    assert lines[0] == "r n b q k b n r"
    assert lines[7] == "R N B Q K B N R"


if __name__ == "__main__":
    for name, func in list(globals().items()):
        if name.startswith("test_") and callable(func):
            func()
            print(f"  PASS: {name}")
    print("All tests passed!")
