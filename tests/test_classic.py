"""The original peg game, checked against its manual."""
import pygame
import pytest
from helpers import heard, make_app, run_for

from classic import (AMATEUR, NO_CLOCK, PROFESSIONAL, PegGame, everywhere,
                     place_name)
from gamemenu import THE_ORIGINAL
from handheld import DIRECTIONS
from players import OVER

# a way to leave one light if A1 is the hole, found by a search
SOLUTION = (
    "C1 left, A3 up right, D1 left, A1 right, F1 left, A5 up, D1 left, "
    "A3 up, A1 right, F3 up left, F5 up, F2 down, D5 right, F5 up, "
    "B5 right, C1 right, E4 up, F3 up left, E1 left, C1 down right, B4 up, "
    "B2 right, C4 up, E3 left, D5 up, C3 up, C1 down right, E3 left")


def with_hole(hole=(0, 0), clock=AMATEUR):
    game = PegGame(0, clock)
    game.dots = set(everywhere()) - {hole}
    return game


def jump(game, name, way):
    game.letter("ABCDEF".index(name[0]))
    game.number("12345".index(name[1]))
    good = game.go(way)
    while game.moving:
        game.update(0.05)
    return good


def test_29_lights_and_a_hole():
    holes = set()
    for seed in range(200):
        game = PegGame(seed)
        assert len(game.dots) == 29
        holes |= set(everywhere()) - game.dots
    assert len(holes) == 30                      # it can be anywhere


def test_a_jump():
    game = with_hole()
    assert jump(game, "C1", "left")
    assert (2, 0) not in game.dots and (1, 0) not in game.dots
    assert (0, 0) in game.dots and len(game.dots) == 28
    assert game.chosen is None


def test_the_order_of_letter_and_number_does_not_matter():
    game = with_hole()
    game.number(0)
    game.letter(2)
    assert game.chosen == (2, 0)
    game.letter(3)                               # a new choice begins
    assert game.chosen is None and game.column == 3


def test_errors_change_nothing():
    game = with_hole()
    before = set(game.dots)
    assert not game.go("left")                   # nothing chosen
    game.letter(0)
    game.number(0)                               # the hole
    assert game.chosen is None
    assert not jump(game, "C1", "right")
    assert not jump(game, "B1", "left")          # out of the field
    assert game.dots == before and game.chosen == (1, 0)


def test_the_whole_solution():
    game = with_hole(clock=NO_CLOCK)
    for step in SOLUTION.split(", "):
        name, way = step.split(" ", 1)
        assert jump(game, name, way), step
    assert game.state == OVER and len(game.dots) == 1
    assert ("game over", 1, "win") in game.events
    assert not jump(game, "A1", "right")


def test_no_jump_left():
    game = with_hole()
    game.dots = {(0, 0), (1, 0), (5, 4)}
    jump(game, "A1", "right")
    assert game.state == OVER
    assert ("game over", 2, "stuck") in game.events


@pytest.mark.parametrize("clock, seconds", (
    (AMATEUR, 8), (PROFESSIONAL, 4), (NO_CLOCK, 0)))
def test_the_clock(clock, seconds):
    game = PegGame(1, clock)
    for _ in range(200):
        game.update(0.1)
    assert game.time == (int(20 / seconds) if seconds else 0)
    game.time = 98
    for _ in range(100):
        game.update(0.1)
    assert (game.state == OVER) == bool(seconds)


@pytest.fixture
def app(tmp_path):
    app = make_app(tmp_path)
    app.welcoming = False
    app.start_play(THE_ORIGINAL, 3)
    app.game.dots = set(everywhere()) - {(0, 0)}
    return app


def test_the_solution_with_the_keys(app):
    ways = {way: key for key, way in DIRECTIONS.items()}
    for step in SOLUTION.split(", "):
        name, way = step.split(" ", 1)
        app.key(ord(name[0].lower()))
        app.key(ord(name[1]))
        assert name in app.spoken[-1] and way in app.spoken[-1]
        app.key(ways[way])
        run_for(app, 0.6, 0.05)
    run_for(app, 2, 0.05)
    assert "one light is left" in app.spoken[-1] and app.records["pegs"]
    app.draw()


def test_words(app):
    app.key(pygame.K_l)
    assert "Row 1: B, C, D, E, F. Row 2: all." in app.spoken[-1]
    app.key(pygame.K_h)
    assert "1 hole: A1" in app.spoken[-1]
    app.key(pygame.K_m)
    assert all(name in app.spoken[-1] for name in ("C1", "A3", "C3"))
    app.key(pygame.K_t)
    assert "29 lights" in app.spoken[-1]
    app.key(pygame.K_a)
    app.key(pygame.K_1)
    assert "hole" in app.spoken[-1] and heard(app, "bad")
    assert place_name((5, 4)) == "F5"
