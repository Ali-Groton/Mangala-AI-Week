"""Tests for board.py: one test (or more) for each Mangala rule."""

import random

import pytest

from board import legal_moves, make_move, new_board, winner


def test_new_board_has_4_stones_in_every_pit():
    assert new_board() == [4, 4, 4, 4, 4, 4, 0, 4, 4, 4, 4, 4, 4, 0]


def test_first_stone_goes_back_into_the_same_pit():
    result = make_move(new_board(), 0, 0)
    assert result.board == [1, 5, 5, 5, 4, 4, 0, 4, 4, 4, 4, 4, 4, 0]
    assert result.next_player == 1


def test_single_stone_moves_to_the_next_pit():
    board = [0, 1, 0, 0, 0, 0, 0, 4, 4, 4, 4, 4, 4, 0]
    result = make_move(board, 0, 1)
    assert result.last_index == 2


def test_last_stone_in_own_treasure_gives_extra_turn():
    result = make_move(new_board(), 0, 3)  # 4 stones: pits 3, 4, 5 and the treasure
    assert result.extra_turn
    assert result.next_player == 0
    assert result.board[6] == 1


def test_making_an_opponent_pit_even_captures_it():
    board = [0, 0, 0, 0, 0, 3, 0, 3, 0, 0, 0, 0, 0, 0]
    result = make_move(board, 0, 5)  # last stone makes pit 7: 3 -> 4
    assert result.captured == 4
    assert result.board[7] == 0
    assert result.board[6] == 5  # 1 sown + 4 captured


def test_making_an_opponent_pit_odd_captures_nothing():
    board = [0, 0, 0, 0, 0, 3, 0, 2, 1, 0, 0, 0, 0, 0]
    result = make_move(board, 0, 5)  # pit 7: 2 -> 3
    assert result.captured == 0
    assert result.board[7] == 3


def test_last_stone_in_own_empty_pit_captures_the_opposite_pit():
    board = [0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 7, 5, 0, 0]
    result = make_move(board, 0, 1)  # last stone in empty pit 2, opposite pit 10 has 7
    assert result.captured == 8
    assert result.board[2] == 0
    assert result.board[10] == 0


def test_own_empty_pit_with_empty_opposite_captures_nothing():
    board = [0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 5, 0, 0]
    result = make_move(board, 0, 1)
    assert result.captured == 0
    assert result.board[2] == 1


def test_opponent_treasure_is_skipped():
    board = [0, 0, 0, 0, 0, 9, 0, 0, 0, 0, 0, 0, 0, 0]
    result = make_move(board, 0, 5)
    assert result.board[13] == 0
    assert result.last_index == 0


def test_player_with_empty_side_takes_the_remaining_stones():
    board = [0, 0, 0, 0, 0, 1, 10, 2, 3, 0, 0, 0, 0, 8]
    result = make_move(board, 0, 5)  # player 0's side is now empty
    assert result.game_over
    assert result.next_player is None
    assert result.board[6] == 16  # 10 + 1 sown + 5 from the other side
    assert result.board[13] == 8


def test_player_1_rules_work_the_same_way():
    result = make_move(new_board(), 1, 10)  # pits 10, 11, 12 and treasure 13
    assert result.extra_turn
    assert result.board[13] == 1


def test_illegal_moves_are_refused():
    with pytest.raises(ValueError):
        make_move(new_board(), 0, 8)  # not player 0's pit
    with pytest.raises(ValueError):
        make_move([0, 4, 4, 4, 4, 4, 0, 4, 4, 4, 4, 4, 4, 0], 0, 0)  # empty pit


def test_make_move_does_not_change_the_old_board():
    board = new_board()
    make_move(board, 0, 2)
    assert board == new_board()


def test_winner():
    assert winner([0] * 6 + [30] + [0] * 6 + [18]) == 0
    assert winner([0] * 6 + [18] + [0] * 6 + [30]) == 1
    assert winner([0] * 6 + [24] + [0] * 6 + [24]) is None


def test_random_games_always_end_with_48_stones():
    random.seed(1)
    for _ in range(500):
        board, player = new_board(), 0
        for _ in range(500):
            result = make_move(board, player, random.choice(legal_moves(board, player)))
            board = result.board
            assert sum(board) == 48
            if result.game_over:
                break
            player = result.next_player
        assert result.game_over
