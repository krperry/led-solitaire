# Research

The game that Play starts is Grandstand's Electronic Solitaire. This says what
is known about it, how it was found, and what is a guess. It is the game with
pegs, not the one with cards. No handheld with card solitaire of that time was
found, so those games are new.

## Sources

Read in December 2026:

- **Manual:** [Internet
  Archive](https://archive.org/details/manuals-handheld-games-Grandstand-Solitaire)
- Pagat on [Klondike](https://www.pagat.com/patience/klondike.html),
  [FreeCell](https://www.pagat.com/patience/freecell.html) and
  [Spider](https://www.pagat.com/patience/spider.html), for the card games

## How the original plays

| Fact | Finding | Source |
|---|---|---|
| Field | 30 red lights in 6 columns, A to F, and 5 rows, 1 to 5 | manual |
| Start | 29 lights and one hole | manual |
| Buttons | A to F, 1 to 5, reset, and eight around a circle for the ways | manual |
| Jump | in all eight directions, over a light into a hole | manual |
| Clock | two digits, counts up to 99, and then the game is over | manual |
| Switch | amateur or professional, where the clock runs faster | manual |
| Year | about 1980 | guess from its looks |

## Guesses and choices

- How long a unit of the clock is. Here it is 8 seconds, or 4 for
  professionals.
- Where the first hole is. Here it can be anywhere. A search found a solution
  for each of the 30 places.
- What happens when no light can jump. The manual only knows the end by the
  clock. Here the game ends at once.
- The error message and all sounds

## Not in the original

- The sounds that tell a blind player what the lights show, and all speech.
  One setting turns them off.
- A setting that turns the clock off
- The keys L, H, M and T

## Rules of the card games

**Klondike:** only kings go to empty columns. You draw one or three cards, and
go through the stock without limit, three times or once. Cards do not go back
from home. The game says so if no useful move is left, also with all cards
that the stock can still bring.

**FreeCell:** a run moves at once only if its cards could be carried one by
one.

**Spider:** a new row is not dealt while a column is empty. A finished run
goes home by itself.

Undo counts as a move. Hints use open cards only, and are no promise that you
can win.

## Where everything here comes from

- **Rules, drawing and words:** written for this game.
- **Sounds:** made from arithmetic by `sounds.py` and `waves.py`. There are no
  recordings of any device, and no music.
- **Voice in the opening announcement:** the speech that comes with Windows.
- **Code for menus, speech and sound:** adapted from LED Baseball and LED
  Football, by the same author, under the MIT License.
- **Icon:** drawn by `picture.py`.

No program, picture or recording of the handheld is in this game. The manual
and pictures were only used to learn how it plays and what it looks like.
