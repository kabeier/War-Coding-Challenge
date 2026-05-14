
def play_war(player1_deck, player2_deck, max_rounds=1000):
    """
    Simulate a simplified two-player game of War.

    Args:
        player1_deck: list of integers representing player 1's deck.
                      Index 0 is the top of the deck.
        player2_deck: list of integers representing player 2's deck.
                      Index 0 is the top of the deck.
        max_rounds: maximum number of rounds before the game is considered a draw.

    Returns:
        A tuple: (winner, rounds)

        winner:
            1 if player 1 wins
            2 if player 2 wins
            0 if the game is a draw

        rounds:
            The number of rounds actually played.

    Simplified rules:
        - Each round, both players reveal the top card of their deck.
        - The higher card wins the round.
        - The round winner places both revealed cards at the bottom of their deck.
        - The winner's card is placed first, then the loser's card.
        - If the cards tie, both revealed cards are discarded.
        - The game ends when one player has no cards left.
        - If both players run out at the same time, the result is a draw.
        - If max_rounds is reached before someone wins, the result is a draw.

    Important:
        The input decks should not be mutated.
        
    Reference code from above:
    def play_war(player1_deck, player2_deck, max_rounds=1000):
    """
    

