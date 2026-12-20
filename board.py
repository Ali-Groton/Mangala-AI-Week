"""Mangala board and rules (official Turkish / MEB tournament rules).

The board is a list of 14 numbers:

        12  11  10   9   8   7        <- player 1 pits
    13                           6    <- treasures (13 = player 1, 6 = player 0)
         0   1   2   3   4   5        <- player 0 pits

Stones move counter-clockwise, which means the index goes up: 0, 1, 2 ... 13, 0.
Player 0 is the human (bottom row), player 1 is the computer (top row).
No function changes the board it gets: make_move returns a new board.
"""

from dataclasses import dataclass

PITS_PER_PLAYER = 6
START_STONES = 4
BOARD_SIZE = 14


@dataclass
class MoveResult:
    board: list          # the board after the move
    last_index: int      # where the last stone landed
    extra_turn: bool     # True if the same player plays again
    captured: int        # stones taken into the treasure by a capture
    game_over: bool
    next_player: int | None  # whose turn it is now (None when the game is over)


def new_board():
    board = [START_STONES] * BOARD_SIZE
    board[treasure_of(0)] = 0
    board[treasure_of(1)] = 0
    return board


def treasure_of(player):
    return 6 if player == 0 else 13


def first_pit_of(player):
    return 0 if player == 0 else 7


def pits_of(player):
    first = first_pit_of(player)
    return range(first, first + PITS_PER_PLAYER)


def opposite_of(index):
    """The pit across the board: 0 <-> 12, 1 <-> 11, ... 5 <-> 7."""
    return 12 - index


def legal_moves(board, player):
    """Pits the player can choose: their own pits that are not empty."""
    return [pit for pit in pits_of(player) if board[pit] > 0]


def next_index(index, player):
    """Next index when sowing. The opponent's treasure is skipped."""
    next_i = (index + 1) % BOARD_SIZE
    if next_i == treasure_of(1 - player):
        next_i = (next_i + 1) % BOARD_SIZE
    return next_i


def make_move(board, player, pit):
    """Plays one move and returns a MoveResult. The old board is not changed."""
    if pit not in legal_moves(board, player):
        raise ValueError(f"Illegal move: pit {pit} for player {player}")

    new = board.copy()
    my_treasure = treasure_of(player)
    hand = new[pit]
    new[pit] = 0

    # Rule 2: the first stone goes back into the same pit.
    # If the pit had only one stone, that stone moves to the next pit.
    index = pit
    if hand > 1:
        new[pit] = 1
        hand -= 1
    while hand > 0:
        index = next_index(index, player)
        new[index] += 1
        hand -= 1

    extra_turn = False
    captured = 0

    if index == my_treasure:
        # Rule 3: last stone in your own treasure -> play again.
        extra_turn = True
    elif index in pits_of(1 - player) and new[index] % 2 == 0:
        # Rule 4: last stone makes an opponent pit even -> take those stones.
        captured = new[index]
        new[my_treasure] += captured
        new[index] = 0
    elif index in pits_of(player) and new[index] == 1:
        # Rule 5: last stone in your own empty pit -> take it and the opposite pit,
        # but only if the opposite pit has stones.
        opposite = opposite_of(index)
        if new[opposite] > 0:
            captured = new[opposite] + 1
            new[my_treasure] += captured
            new[opposite] = 0
            new[index] = 0

    game_over = finish_if_over(new)
    if game_over:
        next_player = None
    elif extra_turn:
        next_player = player
    else:
        next_player = 1 - player

    return MoveResult(new, index, extra_turn, captured, game_over, next_player)


def finish_if_over(board):
    """Rule 6: when one side is empty the game ends.

    The player whose side is empty takes all stones left on the other side.
    Changes the board and returns True if the game is over.
    """
    for player in (0, 1):
        if sum(board[pit] for pit in pits_of(player)) == 0:
            for pit in pits_of(1 - player):
                board[treasure_of(player)] += board[pit]
                board[pit] = 0
            return True
    return False


def winner(board):
    """0 or 1 for the player with more stones in their treasure, None for a draw."""
    score0 = board[treasure_of(0)]
    score1 = board[treasure_of(1)]
    if score0 == score1:
        return None
    return 0 if score0 > score1 else 1
