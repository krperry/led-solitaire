"""Klondike, FreeCell and Spider: deals, moves, undo and secrets."""
import random

import pygame
import pytest
from helpers import make_app, run_for

from cards import KING, cards, new_deck
from game import (CELL, COLUMN, HOME, STOCK, WASTE, FreeCell, Klondike,
                  Spider)
from main import App
from players import OVER

MAKERS = (Klondike, lambda seed: Klondike(seed, draw=3, passes=3), FreeCell,
          Spider, lambda seed: Spider(seed, suits=4))


def everything(game):
    return sorted(c for p in game.piles for c in p.cards)


def set_piles(game, *columns, waste="", stock="", home=0, cells=""):
    """Own cards in the columns: "3 | KS QH" has three covered ones."""
    for pile in game.piles:
        pile.cards, pile.covered = [], 0
    for pile, text in zip(game.of(COLUMN), columns):
        covered, _, text = text.rpartition("|")
        pile.covered = len(covered.split())
        pile.cards = cards(f"{covered} {text}")
    if waste:
        game.one(WASTE).cards = cards(waste)
    if stock:
        game.one(STOCK).cards = cards(stock)
        game.one(STOCK).covered = len(stock.split())
    for pile, one in zip(game.of(CELL), cells.split()):
        pile.cards = cards(one)
    for pile, suit in zip(game.of(HOME), "SHDC"):
        pile.cards = cards(" ".join(
            f"{'A' if n == 1 else n}{suit}" for n in range(1, home + 1)))
    game.take_events()
    return game


def column(game, n):
    return game.of(COLUMN)[n]


def test_the_deals():
    game = Klondike(4)
    assert [len(p.cards) for p in game.of(COLUMN)] == [1, 2, 3, 4, 5, 6, 7]
    assert all(len(p.open) == 1 for p in game.of(COLUMN))
    assert len(game.one(STOCK).cards) == 24
    game = FreeCell(4)
    assert [len(p.cards) for p in game.of(COLUMN)] == [7] * 4 + [6] * 4
    assert not any(p.covered for p in game.piles)
    game = Spider(4)
    assert [len(p.cards) for p in game.of(COLUMN)] == [6] * 4 + [5] * 6
    assert len(game.one(STOCK).cards) == 50
    for count in (1, 2, 4):
        game = Spider(4, suits=count)
        assert len({c.suit for c in everything(game)}) == count
        assert len(everything(game)) == 104


@pytest.mark.parametrize("make", MAKERS)
def test_a_seed_is_a_deal(make):
    assert everything(make(7)) == everything(make(8))
    a, b, c = make(7), make(7), make(8)
    assert [p.cards for p in a.piles] == [p.cards for p in b.piles]
    assert [p.cards for p in a.piles] != [p.cards for p in c.piles]


def test_klondike_moves():
    game = set_piles(Klondike(1), "7S", "2C | 6H 5S", "6D", "KH", "",
                     waste="QS")
    one, two, three, king, empty = game.of(COLUMN)[:5]
    assert game.move(two, 2, one)
    assert [c.short for c in one.cards] == ["7S", "6H", "5S"]
    assert two.open == cards("2C") and ("uncovered", two,
                                        two.top) in game.events
    assert "king" in game.why_not(three, 1, empty)
    assert not game.why_not(king, 1, empty)
    assert game.move(game.one(WASTE), 1, king)
    assert "needs a 4" in game.why_not(three, 1, one)


def test_colors_must_alternate():
    game = set_piles(Klondike(1), "7S", "6C", "6H")
    assert "colors" in game.why_not(column(game, 1), 1, column(game, 0))
    assert not game.why_not(column(game, 2), 1, column(game, 0))
    assert not game.move(column(game, 1), 1, column(game, 0))
    assert game.moves == 0


def test_going_home():
    game = set_piles(Klondike(1), "3S 2H", "AS", "2S")
    spades, hearts = game.of(HOME)[:2]
    assert "ace of hearts is next" in game.why_not(column(game, 0), 1, hearts)
    assert "for hearts" in game.why_not(column(game, 1), 1, hearts)
    assert game.move(column(game, 1), 1, spades)
    assert game.move(column(game, 2), 1, spades)
    assert game.send_home() == 0                 # the 2 of hearts is over it
    assert "one by one" in game.why_not_home(cards("AS 2S"), spades)


def test_draw_three_and_passes():
    game = Klondike(3, draw=3, passes=2)
    before = game.one(STOCK).cards[-3:][::-1]
    game.draw()
    assert game.one(WASTE).cards == before
    for _ in range(7):
        game.draw()
    assert not game.one(STOCK).cards and len(game.one(WASTE).cards) == 24
    first = game.one(WASTE).cards[0]
    assert game.draw() and game.passes == 2      # turned over
    assert game.one(STOCK).cards[-1] == first
    for _ in range(8):
        game.draw()
    assert not game.draw()                       # two passes are all


def test_stuck_looks_at_the_stock_too():
    game = set_piles(Klondike(1), "9S", "9C", "9H", "9D", "7S", "7C", "7H",
                     waste="5S", stock="3H 8H")
    assert not game.useful_moves()
    assert game.hidden_help()                    # the 8 will come
    game = set_piles(Klondike(1), "9S", "9C", "9H", "9D", "7S", "7C", "7H",
                     waste="5S", stock="3H 4H")
    assert not game.hidden_help()
    game.draw()
    assert ("stuck",) in game.events
    game = set_piles(Klondike(1, draw=3), "9S", "9C", "9H", "9D", "7S",
                     "7C", "7H", stock="3H 8H 4H")
    assert not game.hidden_help()                # the 8 stays in the middle


def test_freecell_room():
    game = set_piles(FreeCell(1), "9S 8H 7S 6H", "9C", "KS", "KH", "KD",
                     "KC", "QS", "QD", cells="2S 3S 4S")
    assert "carry 2" in game.why_not(column(game, 0), 3, column(game, 1))
    game.of(CELL)[0].cards = []
    game.of(CELL)[1].cards = []
    assert game.move(column(game, 0), 3, column(game, 1))
    game = set_piles(FreeCell(1), "5S 4H 3S", "", "", cells="2S 3C 4S 5C")
    assert game.room(column(game, 1)) == 2 ** 6
    assert "one card" in game.why_not(column(game, 0), 2, game.of(CELL)[0])
    assert "full" in game.why_not(column(game, 0), 1, game.of(CELL)[0])


def test_spider():
    game = set_piles(Spider(1, suits=4), "6S 5S", "6H", "7D 5S", "9C 5H")
    assert game.move(column(game, 0), 1, column(game, 1))
    assert "no run" in game.why_not(column(game, 1), 2, column(game, 2))
    game.one(STOCK).cards = cards("2C") * 10
    assert not game.draw()                       # a column is empty
    run = "KS QS JS 10S 9S 8S 7S 6S 5S 4S 3S 2S"
    game = set_piles(Spider(1), f"4H | {run}", "9H AS")
    assert game.move(column(game, 1), 1, column(game, 0))
    assert game.home_count == 13
    assert column(game, 0).open == cards("4H")
    assert any(e[0] == "suit done" for e in game.events)


@pytest.mark.parametrize("make", MAKERS)
def test_undo_brings_all_back(make):
    game, dice = make(5), random.Random(1)
    states = []
    for _ in range(60):
        states.append([(p.name, p.cards[:], p.covered) for p in game.piles])
        moves = game.legal_moves()
        if moves and dice.random() < 0.7:
            game.move(*dice.choice(moves))
        else:
            before = len(game.past)
            game.draw()
            if len(game.past) == before:
                states.pop()
        assert len(everything(game)) in (52, 104)
        assert len(game.past) == len(states)
    while states:
        assert game.undo()
        assert states.pop() == [(p.name, p.cards, p.covered)
                                for p in game.piles]
    assert not game.undo()
    game = make(5)
    game.can_undo = False
    game.draw()
    assert not game.undo()


def test_winning():
    game = set_piles(FreeCell(1), "KS", "KH", "KD", "KC", home=10)
    for pile, suit in zip(game.of(HOME), "SHDC"):
        pile.cards += cards(f"J{suit} Q{suit}")
    assert game.send_home() == 4 and game.state == OVER
    assert game.home_count == 52


def test_a_simple_player_can_win_some():
    """Take the hints: some deals come out, and nothing gets lost."""
    won = 0
    for seed in range(40):
        game = Klondike(seed)
        seen = set()
        for _ in range(400):
            if game.state == OVER:
                won += 1
                break
            move = game.hint()
            now = str([p.cards for p in game.piles])
            if move and (now, str(move[1:])) not in seen:
                seen.add((now, str(move[1:])))
                game.move(*move)
            elif not game.draw():
                break
        assert everything(game) == sorted(new_deck(random.Random(1)))
    assert won >= 2


# ---- in the app ----------------------------------------------------------
@pytest.fixture
def app(tmp_path):
    app = make_app(tmp_path)
    app.welcoming = False
    return app


@pytest.mark.parametrize("line", [*App.PLAYS])
def test_every_game_starts_asks_and_draws(app, line):
    app.actions()[line]()
    run_for(app, 2, 0.05)
    for key in app.now.questions():
        app.key(key)
        assert len(app.spoken[-1]) > 4
    app.draw()
    app.key(pygame.K_ESCAPE)
    app.key(pygame.K_ESCAPE)
    assert app.page == "game" and app.count_in <= 0


@pytest.mark.parametrize("line", ("Klondike with help", "Spider with help"))
def test_covered_cards_are_never_told(app, line):
    app.start_play(line, 6)
    dice, g, known = random.Random(2), app.game, set()
    for turn in range(150):
        run_for(app, 0.6, 0.1)
        known |= {c for p in g.piles for c in p.open}
        app.key(dice.choice([ord(c) for c in "ohlsidwf1234567"] + [
            pygame.K_LEFT, pygame.K_RIGHT, pygame.K_UP, pygame.K_DOWN,
            pygame.K_RETURN]))
        known |= {c for p in g.piles for c in p.open}
        hidden = {c.name for p in g.piles for c in p.cards} - {
            c.name for c in known}
        if "is next" not in app.spoken[-1]:      # the rule may name any
            assert not [n for n in hidden if n in app.spoken[-1]]
    app.draw()


def test_taking_and_putting_with_the_keys(app):
    app.start_play("Klondike", 6)
    g = set_piles(app.game, "7S", "2C | 6H 5S", "6D", "KH", "", "4C", "AS",
                  waste="QS", stock="9H")
    app.key(pygame.K_2)
    assert "5 of spades" in app.spoken[-1] and "1 covered" in app.spoken[-1]
    app.key(pygame.K_UP)
    assert app.spoken[-1] == "6 of hearts"
    app.key(pygame.K_UP)
    assert "1 covered" in app.spoken[-1]
    app.key(pygame.K_RETURN)
    assert "2 cards from 6 of hearts" in app.spoken[-1]
    app.draw()
    app.key(pygame.K_1)                          # put down at once
    assert len(column(g, 0).cards) == 3
    run_for(app, 1)
    assert "Uncovered: 2 of clubs" in app.spoken[-1]
    app.key(pygame.K_w)
    app.key(pygame.K_RETURN)
    app.key(pygame.K_4)
    assert column(g, 3).cards == cards("KH QS")
    app.key(pygame.K_7)
    app.key(pygame.K_f)
    assert g.home_count == 1
    app.key(pygame.K_u)
    assert g.home_count == 0 and column(g, 6).cards == cards("AS")
    app.key(pygame.K_3)
    app.key(pygame.K_RETURN)
    app.key(pygame.K_5)
    assert "king" in app.spoken[-1] and app.now.held is None


def test_same_deal_again_and_the_deal_of_the_day(app):
    app.start_play("Klondike", 6)
    first = [p.cards[:] for p in app.game.piles]
    app.key(pygame.K_d)
    app.key(pygame.K_x)
    assert [p.cards for p in app.game.piles] == first
    assert app.game.moves == 0
    app.start_play("Klondike, deal of the day", 1)
    daily = [p.cards[:] for p in app.game.piles]
    app.start_play("Klondike, deal of the day", 2)
    assert [p.cards for p in app.game.piles] == daily


def test_options(app):
    app.chosen.update({"Undo": "off", "Hints": "off",
                       "Cards drawn from the stock": "3",
                       "Times through the stock": "1"})
    app.start_play("Klondike", 6)
    assert app.game.drawn == 3 and app.game.most_passes == 1
    app.key(pygame.K_d)
    app.key(pygame.K_u)
    assert "off" in app.spoken[-1] and len(app.game.one(WASTE).cards) == 3
    app.key(pygame.K_g)
    assert app.spoken[-1] == app.now.columns_text()
    app.key(pygame.K_o)
    assert app.spoken[-1] == app.now.columns_text()
    app.key(pygame.K_i)
    assert "off" in app.spoken[-1]


def test_only_kings_in_empty_columns_of_klondike():
    for rank in range(2, 15):
        game = set_piles(Klondike(1), "", "")
        column(game, 1).cards = [cards("2S")[0]._replace(rank=rank)]
        reason = game.why_not(column(game, 1), 1, column(game, 0))
        assert (reason == "") == (rank == KING)
