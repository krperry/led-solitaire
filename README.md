# LED Solitaire

Solitaire with cards, for blind and sighted players: Klondike, FreeCell and
Spider. You can play it entirely by ear. Sighted players see cards made of
light on a dark table. Both play the same game by the same rules.

Play starts Klondike. To play another one, choose Game in the main menu.

The peg game that was here before is now a game of its own, [LED Peg
Jump](https://github.com/krperry/led-peg-jump).

## Start

On Windows, download the installer from the [latest
release](https://github.com/krperry/led-solitaire/releases/latest) and run it.
You do not need Python or an administrator password. The installer is not
signed, so Windows may warn about it. If there is no release yet, run it from
the source code.

To run from the source code, install [uv](https://docs.astral.sh/uv/) and use:

    uv run main.py

It speaks through JAWS, NVDA or another running screen reader, and uses
Windows speech if there is none.

New to the game? Open Help, then Learn the sounds.
[ACCESSIBILITY.md](ACCESSIBILITY.md) teaches the game by ear.

## Choose a game

The main menu has Play, Game, Options, High scores, Settings and Help. The
game remembers what you chose, also the next time you start it.

- **Klondike:** the solitaire that most people know
- **Klondike, deal of the day:** the same cards for everybody on this day
- **FreeCell:** all cards are open, and four cells help
- **Spider:** two decks and ten columns

Options:

- **Cards drawn from the stock:** 1; 3. At first 1. For Klondike.
- **Times through the stock:** no limit; 3; 1. At first no limit. For
  Klondike: how often you may go through it.
- **Suits in Spider:** 1; 2; 4. At first 1. One is the easiest.
- **Undo:** on or off. At first on. Can you take moves back?
- **Hints:** on or off. At first off. Does I tell a move?
- **Practice:** Klondike with help; FreeCell with help; Spider with help.

## How to play

### Klondike

Bring all cards home: four piles, one for each suit, from ace to king.

There are seven columns. The last card of each is open. In the columns you may
put a card on one that is one higher and of the other color: a red 6 on a
black 7. An empty column takes only a king. When you take the last open card
away, the next one is uncovered.

D draws from the stock to the waste. The top card of the waste can be played.
When the stock is empty, D turns the waste over, as often as the options
allow.

Left and Right Arrow go through the piles, Up and Down Arrow through the cards
of a column. The number keys go to a column, W to the waste.

Press Enter to take the card you are on, with all cards on it. Then go to
another pile and press Enter to put them down. The number keys and F, for
home, put them down at once. Delete lets go.

Without a card in hand, F sends the last card of this pile home. E sends
everything home that can go.

G reads all columns, H this pile, S what is home and how many moves you made,
and L the moves you can see. U takes a move back, I gives a hint, and X deals
the same cards again. Undo and hints can be turned off in the options.

| Key | What it does |
|---|---|
| Left and Right Arrow | Go through the piles |
| Up and Down Arrow | Go through the cards of a pile |
| 1 to 9, and 0 for 10 | Go to a column, or put cards there |
| Enter or Space | Take cards, or put them down |
| D | Draw from the stock |
| W | Go to the waste |
| F | Send this card home |
| E | Send home all cards that can go |
| Delete | Let go of the cards |
| G | All columns |
| H | This pile |
| L | The moves you can see |
| S | Home, moves and stock |
| U | Undo |
| I | Hint |
| X | The same deal again |

### FreeCell

All 52 cards lie open in eight columns. Bring them home by suit, from ace to
king. Almost every deal can be won.

In the columns, put a card on one that is one higher and of the other color.
An empty column takes any card.

There are four free cells, at the left of the piles. Each holds one card for a
while. You can move a run at once if there would be room to carry its cards
one by one through empty cells and columns.

This game has no stock.

Left and Right Arrow go through the piles, Up and Down Arrow through the cards
of a column. The number keys go to a column, W to the waste.

Press Enter to take the card you are on, with all cards on it. Then go to
another pile and press Enter to put them down. The number keys and F, for
home, put them down at once. Delete lets go.

Without a card in hand, F sends the last card of this pile home. E sends
everything home that can go.

G reads all columns, H this pile, S what is home and how many moves you made,
and L the moves you can see. U takes a move back, I gives a hint, and X deals
the same cards again. Undo and hints can be turned off in the options.

The keys are the same as above.

### Spider

Two decks, ten columns. Build runs from king down to ace in one suit. A whole
run goes home by itself. Bring all eight home.

Put a card on one that is one higher, of any suit. But only cards of one suit
move together. An empty column takes any card.

D deals a card on each column. That is not allowed while a column is empty. It
can be done five times.

The options have one, two or four suits. One suit is the easiest.

Left and Right Arrow go through the piles, Up and Down Arrow through the cards
of a column. The number keys go to a column, W to the waste.

Press Enter to take the card you are on, with all cards on it. Then go to
another pile and press Enter to put them down. The number keys and F, for
home, put them down at once. Delete lets go.

Without a card in hand, F sends the last card of this pile home. E sends
everything home that can go.

G reads all columns, H this pile, S what is home and how many moves you made,
and L the moves you can see. U takes a move back, I gives a hint, and X deals
the same cards again. Undo and hints can be turned off in the options.

The keys are the same as above.

These keys work in every game:

| Key | What it does |
|---|---|
| R | What happened last |
| Backspace, or Grave (`) | The last message again |
| F1 | What to do now. Press it again for the full help page. |
| Escape | Stop the game and open the game menu |

The question keys never change the game. The mouse can press the keys and
cards in the picture, but is never needed.

## Practice

Practice is in Options.

- **Klondike with help:** undo and hints are on
- **FreeCell with help:** undo and hints are on
- **Spider with help:** undo and hints are on

## Game controller

You can play with a game controller, but you never need one. Turn on Game
controllers in Settings, and it works as soon as you connect it. The names are
those of an Xbox controller. On a PlayStation controller, A is Cross, B is
Circle, X is Square and Y is Triangle.

### Klondike, FreeCell, Spider

| Control | What it does |
| --- | --- |
| Directional pad or left stick, left and right | Go through the piles. |
| Directional pad or left stick, up and down | Go through the cards of a pile. |
| A | Take cards, or put them down. |
| B | Let go of the cards. |
| X | Draw from the stock. |
| Y | Undo. |
| Left bumper | Send this card home. |
| Right bumper | Send home all cards that can go. |
| Left trigger | All columns. |
| Right trigger | This pile. |
| Right stick, left and right | Choose a character. Press the stick to type it. Go to a column, or put cards there. |
| Right stick, up and down | Choose one of these, and press the stick to do it: Go to the waste; The moves you can see; Home, moves and stock; Hint; The same deal again. |

### In every game

| Control | What it does |
| --- | --- |
| Start | Stop the game and open the game menu, or go on. |
| Back | What to do now. Press it again for the full help page. |
| Press the left stick | The last message again. |

### In the menus

| Control | What it does |
| --- | --- |
| Directional pad or left stick | Up and down choose a line. Hold it to go on. Left goes back. |
| A | Choose the line. |
| B | Go back. |
| X | The last message again. |
| Left and right bumper | The first and the last line. |
| Back | Help. |

The controller vibrates with what happens in the game, if it can. Controller
vibration, in Settings, turns that on or off.

## Updates and problem reports

If you installed this game by itself, it can look for a new version. Choose
Check for updates in the main menu. If there is one, you hear its number, and
you decide whether to install it. Your scores and settings stay. The game
looks by itself only if you turn on Look for updates at the start, in
Settings. Then it asks GitHub, where the game is published, and tells it
nothing about you.

If the game stops with an error or does not answer any more, it writes a
report. The next time you open the game, it asks what to do with it. You can
also choose Send a problem report in the Help menu. You can read the report,
save a copy, write an email with it, or delete it. Nothing is ever sent until
you send the email yourself.

The report tells what went wrong in the game, and the versions of the game, of
Windows and of your screen reader. Your name, your files and other personal
information are not in it. Open the log folder shows where the reports are.
Only the last five are kept.

If you play this game in LED Games, the lines for updates and reports are in
the Settings of LED Games instead. Game controllers, Controller vibration,
Sounds for blind players and the Opening announcement follow the Settings of
LED Games there, until you change one of them in this game.

## Settings

The game remembers your choices and high scores in `%APPDATA%\LED Solitaire`.

- Sounds for blind players: on or off. When off, a game has only the game
  sounds and no speech.
- Game sounds: on or off. These are all the other sounds in a game.
- Announcements: full, short or off
- Speakers: stereo or mono
- Volumes: a master volume and one for each kind of sound. Each can be turned
  off.
- Display: brightness, high contrast, full screen. The window can be any size.
- Opening announcement: on, off, or play it now
- Try the sound device again: if it did not open at the start
- Restore the default settings: asks first

Settings change what you hear and see. They never make the game easier. Your
screen reader sets the volume of the speech.

## Menus

Use Up and Down Arrow or Tab, then Enter or Right Arrow. Left Arrow or Escape
goes back. The mouse also works. Leaving the window stops the game.

## Opening announcement

An announcer welcomes you each time the game starts. Any key skips it, and it
can be turned off or played again in Settings. The words are in
`assets/announcement.txt`. This makes `assets/welcome.wav` from them with
Windows speech:

    uv run make_announcement.py

To use a better voice, record the words and the last line as two 16-bit WAV
files:

    uv run make_announcement.py --voice words.wav --call shout.wav

## Build the Windows installer

    pwsh -File build.ps1

This compiles the game with PyInstaller, runs a self-test on the result and
makes `dist/LEDSolitaireSetup-<version>.exe` with Inno Setup 6. If Inno Setup
is not in `C:\tools\Inno Setup 6`, change the path in `build.ps1`.

The game is made for Windows. The rules, sounds and picture should also work
on Linux and macOS, but that has not been tried.

## Make a release

1. Set the new version in `main.py` and `pyproject.toml`.
2. Add a part for it to the top of `CHANGELOG.md`.
3. Commit and push to `main`.
4. Run `pwsh -File release.ps1`.

## Files

- `game.py`: the rules of Klondike, FreeCell and Spider, with no sound,
  picture or keys
- `tables.py`: their keys, words and sounds
- `gamepad.py` and `gamepad_keys.py`: game controllers, the same in all LED
  games
- `main.py`: the menus, options and high scores
- `cards.py`: cards: the deck, their names and how they look
- `tablesounds.py`: sounds that several games share
- `players.py`: one running game, and the app around it
- `engine.py`: the steady clock under the rules
- `gamemenu.py` and `shell.py`: menus, speech, settings and the window
- `picture.py`, `device.py` and `panel.py`: the drawing
- `sounds.py` and `waves.py`: every sound, made from arithmetic
- `make_announcement.py`, `make_icon.py` and `make_help.py`: make the files in
  `assets`
- `tests/`: run with `uv run pytest`

More to read: [ARCHITECTURE.md](ARCHITECTURE.md), [RESEARCH.md](RESEARCH.md),
[TESTING.md](TESTING.md), [CHECKLIST.md](CHECKLIST.md),
[CHANGELOG.md](CHANGELOG.md) and [ANNOUNCEMENT.md](ANNOUNCEMENT.md).

## License and credits

LED Solitaire is open source under the [MIT License](LICENSE). It is by Ken
Perry and builds on [LED Baseball](https://github.com/krperry/led-baseball)
and [LED Football](https://github.com/krperry/mattal-football).

The installer also contains Python, pygame-ce (LGPL), numpy,
accessible_output2 and other libraries under their own licenses. Their texts
are in the `licenses` folder where the game is installed.
