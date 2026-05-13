"""
Pytest tests for the Simplified War Card Game challenge.

Expected student file:
    solution.py

Expected function:
    play_war(player1_deck, player2_deck, max_rounds=1000)

Run with:
    pytest my_tests.py -v
"""

import pytest

from solution import play_war


# -----------------------------
# Basic win/loss behavior
# -----------------------------

def test_player_one_wins_single_round_game():
    assert play_war([5], [3]) == (1, 1)


def test_player_two_wins_single_round_game():
    assert play_war([2], [9]) == (2, 1)


def test_game_stops_as_soon_as_one_player_is_empty():
    assert play_war([10, 1, 1], [5]) == (1, 1)


# -----------------------------
# Tie behavior
# -----------------------------

def test_single_card_tie_discards_both_and_draws():
    assert play_war([4], [4]) == (0, 1)


def test_tied_cards_are_discarded_and_game_continues():
    # Round 1: 5 ties 5, both discarded
    # Round 2: 9 beats 1, player 1 wins
    assert play_war([5, 9], [5, 1]) == (1, 2)


def test_multiple_ties_can_make_both_players_empty():
    assert play_war([3, 7, 10], [3, 7, 10]) == (0, 3)


# -----------------------------
# Multi-round behavior
# -----------------------------

def test_player_two_wins_after_multiple_rounds():
    # Round 1: 1 loses to 3, player 2 collects [3, 1]
    # Round 2: 2 loses to 4, player 2 collects [4, 2]
    # Player 1 is empty
    assert play_war([1, 2], [3, 4]) == (2, 2)


def test_winner_collects_cards_in_correct_order():
    # Correct collection order matters here.
    # Round 1: P1 plays 9, P2 plays 1 -> P1 deck becomes [2, 9, 1]
    # Round 2: P1 plays 2, P2 plays 8 -> P2 deck becomes [8, 2]
    # Round 3: P1 plays 9, P2 plays 8 -> P1 deck becomes [1, 9, 8]
    # Round 4: P1 plays 1, P2 plays 2 -> P2 deck becomes [2, 1]
    # Round 5: P1 plays 9, P2 plays 2 -> P1 deck becomes [8, 9, 2]
    # Round 6: P1 plays 8, P2 plays 1 -> P1 wins the game
    assert play_war([9, 2], [1, 8]) == (1, 6)


def test_repeated_values_are_allowed():
    assert play_war([6, 6, 1], [5, 5, 10]) == (2, 9)


# -----------------------------
# Empty deck edge cases
# -----------------------------

def test_player_one_empty_at_start_means_player_two_wins_zero_rounds():
    assert play_war([], [1, 2, 3]) == (2, 0)


def test_player_two_empty_at_start_means_player_one_wins_zero_rounds():
    assert play_war([1, 2, 3], []) == (1, 0)


def test_both_players_empty_at_start_is_draw_zero_rounds():
    assert play_war([], []) == (0, 0)


# -----------------------------
# max_rounds behavior
# -----------------------------

def test_max_rounds_zero_means_no_rounds_are_played():
    assert play_war([10], [1], max_rounds=0) == (0, 0)


def test_max_rounds_can_force_draw_before_game_finishes():
    assert play_war([9, 2], [1, 8], max_rounds=3) == (0, 3)


def test_negative_max_rounds_raises_value_error():
    with pytest.raises(ValueError):
        play_war([1], [2], max_rounds=-1)


# -----------------------------
# Input safety
# -----------------------------

def test_function_does_not_mutate_input_decks():
    p1 = [9, 2]
    p2 = [1, 8]

    play_war(p1, p2)

    assert p1 == [9, 2]
    assert p2 == [1, 8]


# -----------------------------
# Larger deterministic case
# -----------------------------

def test_larger_game_finishes_with_expected_result():
    p1 = [12, 3, 8, 6, 14]
    p2 = [7, 10, 2, 9, 4]
    assert play_war(p1, p2) == (1, 19)
    
if __name__ == "__main__":
    import pytest
    raise SystemExit(pytest.main(["-v", "-s", __file__]))