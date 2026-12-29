"""Draws LED Solitaire: the cards. handheld.py draws the original."""
import pygame

from cards import CardPanel
from game import COLUMN
from panel import BLACK, RED, YELLOW


class Board(CardPanel):
    CASE, TRIM = (52, 46, 40), (226, 206, 160)

    def solitaire(self, surface, piles, at, deep, held) -> None:
        """The stock, cells and homes above, the columns below."""
        rows = ([p for p in piles if p.kind != COLUMN],
                [p for p in piles if p.kind == COLUMN])
        for row, top in zip(rows, (142, 252)):
            gap = min(130, 1080 // len(row))
            wide = min(84, gap - 12)
            left = 600 - (gap * len(row) - (gap - wide)) // 2
            for i, pile in enumerate(row):
                x = left + i * gap
                here = piles[at] is pile
                if pile.kind != COLUMN:
                    self.small(surface, (x, top, wide, 84), pile, here)
                    continue
                if not pile.cards:
                    pygame.draw.rect(surface, YELLOW if here else
                                     (70, 72, 84), (x, top, wide, 96),
                                     5 if here else 2, border_radius=7)
                step = min(36, 340 / max(1, len(pile.cards) - 1))
                for n, one in enumerate(pile.cards):
                    covered = n < pile.covered
                    depth = len(pile.cards) - 1 - n
                    taken = held and held[0] is pile and depth < held[1]
                    chosen = here and depth == deep and not covered
                    self.card(surface, (x + 12 * bool(taken), top + n * step,
                                        wide, 96), None if covered else one,
                              chosen or bool(taken))

    def small(self, surface, box, pile, here) -> None:
        box = pygame.Rect(box)
        if pile.cards:
            self.card(surface, box, None if pile.covered else pile.top, here)
        else:
            pygame.draw.rect(surface, YELLOW if here else (70, 72, 84), box,
                             5 if here else 2, border_radius=7)
        label = pile.name.replace("home of ", "").replace("free ", "")
        self.text(surface, label, (box.centerx, box.bottom + 10), 15)


def draw_icon(big: pygame.Surface) -> None:
    pygame.draw.rect(big, (206, 200, 186), (0, 0, 1024, 1024),
                     border_radius=180)
    pygame.draw.rect(big, BLACK, (90, 90, 844, 844), border_radius=80)
    board = Board()
    board.brightness = "bright"
    for x in range(4):
        for y in range(4):
            place = (236 + x * 184, 236 + y * 184)
            if (x, y) == (2, 1):
                pygame.draw.circle(big, (90, 40, 44), place, 40, 8)
            else:
                board.light(big, place, "dot", RED, 50)
