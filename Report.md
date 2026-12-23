# Final Week Mangala – Project Report

Team "Final's week": Ali İhsan Aydoğdu, Sabri Yiğit Düzdemir, Selin Koçak, Yağmur Hanbay

> Sections 1–4 are due on 23 December. Sections 5–8 will be added by 12 January.

## 1. Introduction

Mangala is a traditional Turkish strategy game. It is taught in schools and played in tournaments, but younger people know it less and less. To play it you need a physical board and someone who already knows the rules, and there are few simple digital versions that follow the Turkish rules.

Our goal is a small desktop game where two people can play Mangala on one computer, or one person can play against a computer opponent. It is for school students who want to practise the official rules, players who want to train alone, and friends who want to play together. We also chose this project because we wanted to learn how a game AI decides on a move.

## 2. Related work

| Project | What it does well | Where it falls short for us |
|---|---|---|
| Board Lore (Android) | A collection of 15 classic games, including Mangala, with an easy, medium and hard computer opponent | Mangala is one game among many; the computer does not show why it plays a move |
| Mankala – Köçürme – Mangala (Android) | Offline 1v1 on one phone and three computer opponents | Closed app: you cannot see or learn how the AI decides |
| Kalah websites (Board Game Arena, WorldTree Software) | Free in the browser; WorldTree has three AI levels | They use Kalah rules (no even-number capture), not Turkish Mangala rules |

Mangala belongs to the mancala family. Irving, Donkers and Uiterwijk ("Solving Kalah", ICGA Journal 23(3), 2000) solved Kalah for small boards with game-tree search. This shows that search-based AI such as minimax works well for this kind of game.

**What we do differently:** we follow the official MEB tournament rules (4 basic rules) exactly and test every rule automatically, and our AI is plain, readable Python, so its moves and scores can be explained.

## 3. Requirements and scope

**Must-have**

| Requirement | Status (23 Dec) |
|---|---|
| Board with 12 pits and 2 treasures, all 4 basic Turkish (MEB) rules | Done |
| Graphical board, two players on one computer, mouse clicks | Done |
| Computer opponent with minimax | In progress: works on its own, not in the game window yet |
| Difficulty levels (search depth 2, 4, 6) | In progress |
| Move hints with the AI's score for each pit | In progress |

**Nice-to-have (only if time allows):** alpha-beta pruning (faster AI), undo last move, simple sound effects.

**Out of scope:** online multiplayer, mobile version, user accounts.

**Other requirements:** the game must run on Windows, macOS and Linux with Python 3.10+ and Pygame, by following the README.

## 4. Design

The program has three parts. The rules are in one file, and the window and the AI only use them through a few functions.

```mermaid
flowchart TD
    G["game.py<br/>Pygame window, clicks, turns"] --> B["board.py<br/>board and rules"]
    G -.->|planned| A["ai.py<br/>minimax"]
    A --> B
    T["tests/<br/>pytest"] --> B
    T --> A
```

**Board.** The board is a list of 14 numbers. Indexes 0–5 are Player 1's pits and 6 is Player 1's treasure; 7–12 are Player 2's pits and 13 is Player 2's treasure. Stones move counter-clockwise, so sowing just increases the index. The pit opposite index `i` is `12 - i`.

```
        12  11  10   9   8   7        <- Player 2
    13                           6    <- treasures
         0   1   2   3   4   5        <- Player 1
```

**Rules (`board.py`).** The main function is `make_move(board, player, pit)`. It:

1. takes all stones from the pit and puts the first one back (a single stone moves to the next pit),
2. sows the rest one by one, skipping the opponent's treasure,
3. checks where the last stone landed: own treasure → extra turn; opponent pit made even → capture; own empty pit → capture it and the opposite pit,
4. ends the game if one side is empty (that player takes the stones left on the other side).

It never changes the board it gets; it returns a new board together with what happened (`extra_turn`, `captured`, `game_over`, `next_player`). This keeps the rules easy to test, and the AI can try moves on copies of the board.

**Game window (`game.py`).** A normal Pygame loop: read events, update the game, draw, repeat 60 times a second. A click is turned into a pit number; if it is a legal move for the current player, `make_move` is called and the message line is updated. `game.py` contains no rules itself.

**Computer opponent (`ai.py`).** Minimax looks a few moves ahead. It plays each possible move on a copy of the board, then the opponent's best answer, and so on. At the end it scores the board as *own treasure − opponent treasure* and picks the move with the best score. After an extra turn the same player moves again. The difficulty level is the search depth (easy 2, normal 4, hard 6). The same scores will be shown as move hints.

**Technologies.** Python 3, Pygame for the window, pytest for tests, GitHub for version control.

**Design changes so far.** Our first interface was a web page (HTML and JavaScript). We moved back to Python and Pygame so that the whole project is in one language and every member can explain every file.

## 5. Team contributions

*To be completed by 12 January.*

## 6. Testing

*To be completed by 12 January.*

## 7. AI usage

*To be completed by 12 January.*

## 8. Conclusion

*To be completed by 12 January.*
