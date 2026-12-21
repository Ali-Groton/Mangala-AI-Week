"""Mangala game window (Pygame). Two players on one computer (1v1).

Run:  python game.py
Click one of your pits to play. R = new game, Esc = quit.
The rules come from board.py; this file only draws the board and handles clicks.
"""

import math
import sys

import pygame

from board import legal_moves, make_move, new_board, treasure_of, winner

WIDTH, HEIGHT = 1000, 620
PLAYER_NAMES = ["Player 1", "Player 2"]

# Colours (same palette as our first web design)
BACKGROUND = (42, 26, 16)
WOOD = (107, 66, 38)
PIT = (61, 36, 20)
CREAM = (245, 233, 211)
ORANGE = (255, 138, 31)
MUTED = (201, 169, 138)
HIGHLIGHT = (255, 210, 122)
STONE_COLOURS = [CREAM, ORANGE, (224, 164, 88), (217, 195, 165)]

# Board layout
BOARD_RECT = pygame.Rect(60, 150, 880, 320)
PIT_RADIUS = 40
COLUMN_X = [262 + column * 95 for column in range(6)]
TOP_ROW_Y, BOTTOM_ROW_Y = 230, 390
NEW_GAME_BUTTON = pygame.Rect(810, 45, 150, 44)
STONE_RADIUS = 6

# Where the stones sit inside a pit: a small spiral, so they do not overlap.
# 13 places fit in a pit; with more stones the number under the pit tells the count.
STONE_OFFSETS = [(9 * math.sqrt(k + 0.5) * math.cos(k * 2.4), 9 * math.sqrt(k + 0.5) * math.sin(k * 2.4)) for k in range(13)]


def pit_center(index):
    """Screen position of a pit. Player 1 pits 0-5 go left to right at the bottom,
    player 2 pits 7-12 go right to left at the top (counter-clockwise)."""
    if index < 6:
        return COLUMN_X[index], BOTTOM_ROW_Y
    return COLUMN_X[12 - index], TOP_ROW_Y


def treasure_rect(player):
    """Player 1's treasure is on the right, player 2's on the left."""
    x = 810 if player == 0 else 80
    return pygame.Rect(x, 190, 110, 240)


def pit_at(position):
    """The pit under the mouse, or None."""
    for index in list(range(0, 6)) + list(range(7, 13)):
        x, y = pit_center(index)
        if math.dist(position, (x, y)) <= PIT_RADIUS:
            return index
    return None


class Game:
    def __init__(self):
        self.reset()

    def reset(self):
        self.board = new_board()
        self.player = 0
        self.last_index = None
        self.game_over = False
        self.message = f"{PLAYER_NAMES[0]} starts: choose one of your pits"

    def click_pit(self, pit):
        if self.game_over or pit not in legal_moves(self.board, self.player):
            return
        name = PLAYER_NAMES[self.player]
        result = make_move(self.board, self.player, pit)
        self.board = result.board
        self.last_index = result.last_index

        if result.game_over:
            self.game_over = True
            self.message = self.result_text()
            return

        self.player = result.next_player
        next_name = PLAYER_NAMES[self.player]
        if result.extra_turn:
            self.message = f"Last stone in the treasure: {name} plays again"
        elif result.captured:
            self.message = f"{name} captured {result.captured} stones. {next_name}'s turn"
        else:
            self.message = f"{next_name}'s turn"

    def result_text(self):
        score0 = self.board[treasure_of(0)]
        score1 = self.board[treasure_of(1)]
        win = winner(self.board)
        if win is None:
            return f"Draw! {score0} - {score1}"
        return f"{PLAYER_NAMES[win]} wins {max(score0, score1)} - {min(score0, score1)}!"


def load_fonts():
    return {
        "title": pygame.font.SysFont("segoeui,arial", 36, bold=True),
        "text": pygame.font.SysFont("segoeui,arial", 22),
        "bold": pygame.font.SysFont("segoeui,arial", 22, bold=True),
        "small": pygame.font.SysFont("segoeui,arial", 18, bold=True),
    }


def draw_text(screen, font, text, colour, center):
    surface = font.render(text, True, colour)
    screen.blit(surface, surface.get_rect(center=center))


def draw_pit(screen, fonts, game, index, mouse_pos):
    x, y = pit_center(index)
    pygame.draw.circle(screen, PIT, (x, y), PIT_RADIUS)

    for k in range(min(game.board[index], len(STONE_OFFSETS))):
        dx, dy = STONE_OFFSETS[k]
        pygame.draw.circle(screen, STONE_COLOURS[k % 4], (x + dx, y + dy), STONE_RADIUS)

    # Rings: last move, pits you can play, the pit under the mouse
    playable = not game.game_over and index in legal_moves(game.board, game.player)
    if playable and pit_at(mouse_pos) == index:
        pygame.draw.circle(screen, HIGHLIGHT, (x, y), PIT_RADIUS + 4, 4)
    elif index == game.last_index:
        pygame.draw.circle(screen, ORANGE, (x, y), PIT_RADIUS + 3, 2)
    elif playable:
        pygame.draw.circle(screen, MUTED, (x, y), PIT_RADIUS + 3, 1)

    # Stone count above the top row and below the bottom row
    label_y = y - PIT_RADIUS - 14 if index > 6 else y + PIT_RADIUS + 14
    draw_text(screen, fonts["small"], str(game.board[index]), CREAM, (x, label_y))


def draw_treasure(screen, fonts, game, player):
    rect = treasure_rect(player)
    pygame.draw.rect(screen, PIT, rect, border_radius=50)
    count = game.board[treasure_of(player)]
    for k in range(count):
        x = rect.x + 28 + (k % 4) * 18
        y = rect.bottom - 22 - (k // 4) * 17
        pygame.draw.circle(screen, STONE_COLOURS[k % 4], (x, y), STONE_RADIUS)
    if game.last_index == treasure_of(player):
        pygame.draw.rect(screen, ORANGE, rect.inflate(6, 6), 2, border_radius=52)


def draw_player_label(screen, fonts, game, player, center):
    active = not game.game_over and game.player == player
    score = game.board[treasure_of(player)]
    text = f"{PLAYER_NAMES[player]}  ·  {score} stones"
    draw_text(screen, fonts["bold"] if active else fonts["text"], text, HIGHLIGHT if active else MUTED, center)


def draw(screen, fonts, game, mouse_pos):
    screen.fill(BACKGROUND)

    # Top bar
    screen.blit(fonts["title"].render("Final Week Mangala", True, CREAM), (40, 30))
    screen.blit(fonts["text"].render("1v1 on one computer  ·  vs Computer: coming soon", True, MUTED), (42, 78))
    pygame.draw.rect(screen, ORANGE, NEW_GAME_BUTTON, border_radius=22)
    draw_text(screen, fonts["bold"], "New game", BACKGROUND, NEW_GAME_BUTTON.center)

    # Board
    pygame.draw.rect(screen, WOOD, BOARD_RECT, border_radius=70)
    for player in (0, 1):
        draw_treasure(screen, fonts, game, player)
    for index in list(range(0, 6)) + list(range(7, 13)):
        draw_pit(screen, fonts, game, index, mouse_pos)

    draw_player_label(screen, fonts, game, 1, (WIDTH // 2, 132))
    draw_player_label(screen, fonts, game, 0, (WIDTH // 2, 500))
    draw_text(screen, fonts["bold"] if game.game_over else fonts["text"], game.message,
              ORANGE if game.game_over else CREAM, (WIDTH // 2, 560))


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Final Week Mangala")
    fonts = load_fonts()
    clock = pygame.time.Clock()
    game = Game()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_r:
                game.reset()
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if NEW_GAME_BUTTON.collidepoint(event.pos):
                    game.reset()
                else:
                    pit = pit_at(event.pos)
                    if pit is not None:
                        game.click_pit(pit)

        draw(screen, fonts, game, pygame.mouse.get_pos())
        pygame.display.flip()
        clock.tick(60)


if __name__ == "__main__":
    main()
