# Tide Gate Escape

A one-level desktop puzzle about timing. Cross a 5×5 maze and reach the green exit.

## Screenshots

| Blue gates open at the start | Amber gates open after a wait |
| --- | --- |
| ![The player is at the start on turn zero, with blue gates open.](docs/screenshots/blue-gates-open.png) | ![The player is beside the open amber gate on turn five.](docs/screenshots/amber-gates-open.png) |

## Play

Run from the repository root with Python 3.10 or later and Tkinter available.

```sh
python app.py
```

- Move with the arrow keys. Press Space or click **Wait** to stay in place for a turn.
- Blue gates (`B`) start open. Every valid move or wait flips which gate color allows entry. Bumping into a wall or a closed gate leaves the turn counter and gate phase unchanged.
- If a gate closes under you, you can still leave it or wait on it.
- Press **R** or click **Reset** to start over.

## Verify the level

```sh
python -m unittest discover -v
```

The solver uses breadth-first search over `(row, column, open_color)` and shares the game's movement rules. The tests verify an 11-turn shortest route and exhaust the reachable states with waiting disabled. Each step flips both square parity and gate phase. Waiting flips just the phase, which makes new routes possible.
