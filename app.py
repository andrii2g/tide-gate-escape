"""Tkinter desktop game for Tide Gate Escape."""

import tkinter as tk
from tkinter import ttk

from puzzle import AMBER, BLUE, BOARD, START, advance, at_exit


BACKGROUND = "#101c29"
WATER = "#0c1520"
FLOOR = "#273b4b"
TEXT = "#eaf2f8"
MUTED = "#b2c3d0"
CELL_SIZE = 64
GATE_COLORS = {BLUE: "#89dcff", AMBER: "#ffd185"}
GATE_NAMES = {BLUE: "Blue", AMBER: "Amber"}
GATE_FILLS = {BLUE: "#225570", AMBER: "#684f27"}
ARROW_KEYS = {"Right": "right", "Down": "down", "Left": "left", "Up": "up"}


class Game:
    def __init__(self, window: tk.Tk):
        self.window = window
        window.title("Tide Gate Escape")
        window.configure(bg=BACKGROUND)
        window.resizable(False, False)

        frame = tk.Frame(window, bg=BACKGROUND, padx=24, pady=18)
        frame.pack()
        tk.Label(
            frame, text="Tide Gate Escape", font=("Segoe UI", 21, "bold"),
            bg=BACKGROUND, fg=TEXT,
        ).pack(anchor="w")

        header = tk.Frame(frame, bg=BACKGROUND, pady=8)
        header.pack(fill="x")
        self.phase_label = tk.Label(header, bg=BACKGROUND, font=("Segoe UI", 11, "bold"))
        self.phase_label.pack(side="left")
        self.turn_label = tk.Label(header, bg=BACKGROUND, fg=TEXT, font=("Segoe UI", 11))
        self.turn_label.pack(side="right")

        self.board = tk.Canvas(
            frame, width=len(BOARD[0]) * CELL_SIZE, height=len(BOARD) * CELL_SIZE,
            bg=WATER, highlightthickness=0, takefocus=False,
        )
        self.board.pack()

        self.message = tk.Label(frame, bg=BACKGROUND, fg=TEXT, pady=6, font=("Segoe UI", 10))
        self.message.pack(fill="x")

        controls = tk.Frame(frame, bg=BACKGROUND)
        controls.pack()
        self.wait_button = ttk.Button(controls, text="Wait", command=self.wait)
        self.wait_button.pack(side="left", padx=4)
        self.reset_button = ttk.Button(controls, text="Reset", command=self.reset)
        self.reset_button.pack(side="left", padx=4)
        tk.Label(
            frame, text="Arrows to move  ·  Space to wait  ·  R to reset",
            bg=BACKGROUND, fg=MUTED, font=("Segoe UI", 10),
        ).pack(pady=(9, 0))

        for key, action in ARROW_KEYS.items():
            window.bind(f"<KeyPress-{key}>", lambda event, action=action: self.play(action))
        window.bind("<KeyPress-space>", self.on_space)
        window.bind("<KeyPress-r>", lambda event: self.reset())
        window.bind("<KeyPress-R>", lambda event: self.reset())
        self.board.bind("<Button-1>", lambda event: self.board.focus_set())
        self.reset()

    def on_space(self, event: tk.Event) -> None:
        if event.widget not in (self.wait_button, self.reset_button):
            self.wait()

    def wait(self) -> None:
        self.play("wait")

    def play(self, action: str) -> None:
        if at_exit(self.state):
            return
        next_state = advance(self.state, action)
        if next_state is None:
            self.message.configure(text="That way is blocked.")
            return

        self.state = next_state
        self.turns += 1
        if at_exit(self.state):
            self.message.configure(text=f"Escaped in {self.turns} turns!")
            self.wait_button.state(["disabled"])
        else:
            self.message.configure(text="")
        self.render()

    def reset(self) -> None:
        self.state = START
        self.turns = 0
        self.message.configure(text="")
        self.wait_button.state(["!disabled"])
        self.board.focus_set()
        self.render()

    def render(self) -> None:
        phase = self.state.open_color
        self.phase_label.configure(text=f"{GATE_NAMES[phase]} gates open", fg=GATE_COLORS[phase])
        self.turn_label.configure(text=f"Turns: {self.turns}")
        self.board.delete("all")

        for row, tiles in enumerate(BOARD):
            for column, tile in enumerate(tiles):
                self.draw_tile(row, column, tile)

        center_x = self.state.column * CELL_SIZE + CELL_SIZE / 2
        center_y = self.state.row * CELL_SIZE + CELL_SIZE / 2 + 3
        self.board.create_oval(
            center_x - 13, center_y - 13, center_x + 13, center_y + 13,
            fill=TEXT, outline=BACKGROUND, width=2,
        )
        self.board.create_oval(
            center_x - 4, center_y - 4, center_x + 4, center_y + 4,
            fill="#28566b", outline="",
        )

    def draw_tile(self, row: int, column: int, tile: str) -> None:
        x, y = column * CELL_SIZE, row * CELL_SIZE
        is_gate = tile in GATE_COLORS
        if tile == "#":
            fill, outline = WATER, "#172637"
        elif tile == "E":
            fill, outline = "#204c42", "#79e4bc"
        elif is_gate:
            fill = GATE_FILLS[tile] if tile == self.state.open_color else BACKGROUND
            outline = GATE_COLORS[tile]
        else:
            fill, outline = FLOOR, "#3c5366"

        self.board.create_rectangle(
            x + 2, y + 2, x + CELL_SIZE - 2, y + CELL_SIZE - 2,
            fill=fill, outline=outline,
        )
        if is_gate and tile != self.state.open_color:
            for offset in (23, 32, 41):
                self.board.create_line(x + 12, y + offset, x + 52, y + offset, fill=outline, width=2)

        if is_gate or tile in ("S", "E"):
            label = {"S": "START", "E": "EXIT"}.get(tile, tile)
            self.board.create_text(
                x + 8, y + 6, text=label, anchor="nw", fill=TEXT,
                font=("Segoe UI", 8, "bold"),
            )


def main() -> None:
    window = tk.Tk()
    Game(window)
    window.mainloop()


if __name__ == "__main__":
    main()
