"""LED Solitaire, for blind and sighted players. Run: uv run main.py"""
import shell
import tables
from gamemenu import DRILLS, EXTENDED, ORIGINAL, THE_ORIGINAL, choices
from handheld import CLOCK, OPTIONS, PlayPegs
from picture import Board
from players import PlayApp, pages, topics
from shell import VOLUMES
from tables import (DRAW, HINTS, PASSES, SPIDER, UNDO, PlayFreeCell,
                    PlayKlondike, PlaySpider)


class App(PlayApp):
    NAME = "LED Solitaire"
    VERSION = "1.0.0"                    # keep the same as pyproject.toml
    PICTURE = Board
    CHANNELS = {"arcade": "Game volume", "keys": "Key volume"}
    VOLUME_LINES = ("Game volume", "Key volume")
    PLAYS = {
        THE_ORIGINAL: (PlayPegs, {}),
        "Klondike": (PlayKlondike, {}),
        "Klondike, deal of the day": (PlayKlondike, {"daily": True}),
        "FreeCell": (PlayFreeCell, {}),
        "Spider": (PlaySpider, {}),
        "Klondike with help": (PlayKlondike, {"help_": True}),
        "FreeCell with help": (PlayFreeCell, {"help_": True}),
        "Spider with help": (PlaySpider, {"help_": True})}
    GAMES = {ORIGINAL: (THE_ORIGINAL,),
             EXTENDED: ("Klondike", "Klondike, deal of the day", "FreeCell",
                        "Spider")}
    GAME_OPTIONS = {
        ORIGINAL: [CLOCK],
        EXTENDED: [DRAW, PASSES, SPIDER, UNDO, HINTS, DRILLS]}
    OPTIONS = {
        **choices(GAMES), **OPTIONS, **tables.OPTIONS,
        "Game volume": (VOLUMES, "80"), "Key volume": (VOLUMES, "60")}
    PAGES = pages(PLAYS, ("Klondike with help", "FreeCell with help",
                          "Spider with help"))
    TEXTS = {
        **topics(PLAYS),
        "About": [f"{NAME}, version {VERSION}. It plays like Grandstand's "
                  "Electronic Solitaire, made again from its manual, and has "
                  "Klondike, FreeCell and Spider too. It is fan-made and is "
                  "not connected with its makers. The source code is at "
                  "github.com/krperry/led-solitaire."]}
    RECORDS = {
        "pegs": "The original: solved in {} on the clock",
        "klondike": "Klondike: won with {} moves",
        "freecell": "FreeCell: won with {} moves",
        "spider": "Spider: won with {} moves"}
    TRIES = ("Klondike", "FreeCell", "Spider", THE_ORIGINAL)


if __name__ == "__main__":
    shell.main(App)
