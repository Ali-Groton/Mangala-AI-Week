# Final Week Mangala

Mangala is a traditional Turkish strategy game. This project is a digital version that follows the official Turkish (MEB) tournament rules. Right now two players can play against each other on one computer. A computer opponent (minimax) is in progress.

![Screenshot of the game](docs/screenshot.png)

## Features

- Two players on one computer (1v1)
- The 4 basic rules of the official Turkish (MEB) tournament rules: sowing (with the single-stone rule), extra turn, even capture, empty-pit capture, and game end
- Shows whose turn it is, stone counts, the last move, captures and the winner
- In progress: play against the computer (easy, normal, hard)

## Install and run

You need **Python 3.10 or newer** ([python.org/downloads](https://www.python.org/downloads/)).

1. Download the project:
   ```
   git clone https://github.com/Ali-Groton/Mangala-Project.git
   cd Mangala-Project
   ```
   (Or on GitHub: **Code → Download ZIP**, unzip it and open a terminal in the folder.)
2. Install the libraries:
   ```
   pip install -r requirements.txt
   ```
   If `pip` is not found, use `python -m pip install -r requirements.txt`.
3. Start the game:
   ```
   python game.py
   ```

## How to play

- Player 1 uses the bottom row, Player 2 the top row. Player 1's treasure is on the right.
- Click one of your pits. Your stones are sown counter-clockwise, one by one.
- Last stone in your treasure: you play again.
- Last stone makes an opponent pit even: you take those stones.
- Last stone in your own empty pit: you take it and the stones in the opposite pit.
- When one side is empty the game ends. The player with more stones wins.
- **New game** button or `R`: start again. `Esc`: quit.

## Run the tests

```
pytest
```

## Project structure

| File | What it does | Main author |
|---|---|---|
| `board.py` | Board and all game rules | Ali İhsan Aydoğdu |
| `game.py` | Pygame window, clicks and drawing | Selin Koçak |
| `ai.py` | Computer opponent with minimax (in progress) | Sabri Yiğit Düzdemir |
| `tests/` | Tests for the rules and the AI | Yağmur Hanbay |
| `Report.md` | Project report | Whole team |
| `presentations/` | Slides of our presentations | Whole team |

## Team

Final's week: Ali İhsan Aydoğdu, Sabri Yiğit Düzdemir, Selin Koçak, Yağmur Hanbay
