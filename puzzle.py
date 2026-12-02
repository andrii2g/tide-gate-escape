"""Rules and shortest-route search for the bundled level."""

from collections import deque
from typing import NamedTuple


BOARD = (
    "S..##",
    ".#B#.",
    "...A.",
    "####B",
    "###E.",
)
BLUE = "B"
AMBER = "A"
MOVES = {
    "right": (0, 1),
    "down": (1, 0),
    "left": (0, -1),
    "up": (-1, 0),
    "wait": (0, 0),
}


class State(NamedTuple):
    row: int
    column: int
    open_color: str


START = State(0, 0, BLUE)


def at_exit(state: State) -> bool:
    return BOARD[state.row][state.column] == "E"


def advance(state: State, action: str) -> State | None:
    """Return the next state, or None if the action cannot be taken."""
    if at_exit(state):
        return None

    row_delta, column_delta = MOVES[action]
    row = state.row + row_delta
    column = state.column + column_delta
    if not (0 <= row < len(BOARD) and 0 <= column < len(BOARD[row])):
        return None

    tile = BOARD[row][column]
    if tile == "#":
        return None
    if action != "wait" and tile in (BLUE, AMBER) and tile != state.open_color:
        return None

    next_color = AMBER if state.open_color == BLUE else BLUE
    return State(row, column, next_color)


def solve(*, allow_wait: bool = True) -> list[str] | None:
    """Find a shortest route from the start or exhaust the reachable states."""
    actions = tuple(action for action in MOVES if allow_wait or action != "wait")
    queue = deque([(START, [])])
    seen = {START}

    while queue:
        state, route = queue.popleft()
        if at_exit(state):
            return route

        for action in actions:
            next_state = advance(state, action)
            if next_state is None or next_state in seen:
                continue
            seen.add(next_state)
            queue.append((next_state, [*route, action]))

    return None
