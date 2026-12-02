import unittest

from puzzle import AMBER, BLUE, START, State, advance, at_exit, solve


class PuzzleTests(unittest.TestCase):
    def test_moves_and_wait_alternate_the_open_color(self):
        self.assertEqual(advance(START, "right"), State(0, 1, AMBER))
        self.assertEqual(advance(START, "wait"), State(0, 0, AMBER))
        self.assertEqual(advance(State(0, 0, AMBER), "wait"), START)

    def test_walls_and_board_edges_block_movement(self):
        self.assertIsNone(advance(START, "up"))
        self.assertIsNone(advance(START, "left"))
        self.assertIsNone(advance(State(0, 1, AMBER), "down"))

    def test_gate_entry_checks_the_phase_before_the_move(self):
        self.assertIsNone(advance(State(2, 2, BLUE), "right"))
        self.assertEqual(advance(State(2, 2, AMBER), "right"), State(2, 3, BLUE))
        self.assertIsNone(advance(State(2, 4, AMBER), "down"))
        self.assertEqual(advance(State(2, 4, BLUE), "down"), State(3, 4, AMBER))

    def test_player_can_wait_on_or_leave_a_closed_gate(self):
        closed_gate = State(2, 3, BLUE)
        self.assertEqual(advance(closed_gate, "wait"), State(2, 3, AMBER))
        self.assertEqual(advance(closed_gate, "right"), State(2, 4, AMBER))

    def test_shortest_route_reaches_exit_in_eleven_turns(self):
        route = solve()
        self.assertIsNotNone(route)
        self.assertEqual(len(route), 11)
        self.assertEqual(route.count("wait"), 2)

        state = START
        for action in route:
            state = advance(state, action)
            self.assertIsNotNone(state)
        self.assertTrue(at_exit(state))
        self.assertIsNone(advance(state, "wait"))
        self.assertIsNone(advance(state, "right"))

    def test_exit_is_unreachable_without_waiting(self):
        self.assertIsNone(solve(allow_wait=False))


if __name__ == "__main__":
    unittest.main()
