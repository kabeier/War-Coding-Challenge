# Simplified War Card Game

## Problem

Implement a function called `play_war` that simulates a simplified two-player version of the card game **War**.

```python
def play_war(player1_deck, player2_deck, max_rounds=1000):
    pass
```

Each deck is a list of integers.

The card at index `0` is the **top** of the deck.

Higher integers represent stronger cards.

For example:

```python
player1_deck = [5, 1, 9]
player2_deck = [3, 8, 2]
```

Player 1's first card is `5`.
Player 2's first card is `3`.
Player 1 wins that round because `5 > 3`.

---

## Game Rules

On each round:

1. Player 1 reveals the top card of their deck.
2. Player 2 reveals the top card of their deck.
3. The player with the higher card wins the round.
4. The winner places both revealed cards at the bottom of their deck.
5. The winner's card goes first, then the loser's card.
6. If both cards are equal, both cards are discarded.
7. The game ends when one player has no cards left.
8. If both players run out of cards at the same time, the game is a draw.
9. If `max_rounds` is reached before either player wins, the game is a draw.

---

## Return Value

Return a tuple in this format:

```python
(winner, rounds)
```

Where `winner` is:

```text
1    if player 1 wins
2    if player 2 wins
0    if the game is a draw
```

And `rounds` is the number of rounds played.

---

## Constraints

- `player1_deck` and `player2_deck` will be lists of integers.
- The decks may be empty.
- Cards may repeat.
- Card values may be any integers.
- `max_rounds` will be an integer.
- If `max_rounds` is negative, raise a `ValueError`.
- Your function should not mutate the original input lists.
- You do not need to create classes.
- You may create helper functions if you want.
- Do not use randomness in this function.

---

## Examples

### Example 1

```python
play_war([5], [3])
```

Expected output:

```python
(1, 1)
```

Explanation:

Player 1 plays `5`.
Player 2 plays `3`.
Player 1 wins the round and player 2 has no cards left.

---

### Example 2

```python
play_war([2], [9])
```

Expected output:

```python
(2, 1)
```

Explanation:

Player 2 wins because `9 > 2`.

---

### Example 3

```python
play_war([4], [4])
```

Expected output:

```python
(0, 1)
```

Explanation:

Both cards tie, so both cards are discarded.
Both players run out of cards at the same time, so the game is a draw.

---

### Example 4

```python
play_war([10, 1], [5])
```

Expected output:

```python
(1, 1)
```

Explanation:

Player 1 wins the first round.
Player 2 has no cards left, so the game ends immediately.

---

### Example 5

```python
play_war([1, 2], [3, 4], max_rounds=3)
```

Expected output:

```python
(2, 2)
```

Explanation:

Player 2 wins both rounds and player 1 runs out of cards.

---

### Example 6

```python
play_war([1], [2], max_rounds=0)
```

Expected output:

```python
(0, 0)
```

Explanation:

No rounds are allowed, so the game immediately ends in a draw.