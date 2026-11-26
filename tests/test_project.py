import ast
import unittest
from pathlib import Path

# Load the actual game functions without executing its top-level GUI loop.
tree = ast.parse((Path(__file__).resolve().parents[1] / "TicTacToe.py").read_text(encoding="utf-8"))
names = {"check_winner", "is_full", "reset"}
module = ast.Module(body=[node for node in tree.body if isinstance(node, ast.FunctionDef) and node.name in names], type_ignores=[])
ns = {}
exec(compile(module, "TicTacToe.py", "exec"), ns)

class GameTests(unittest.TestCase):
    def setUp(self):
        ns["reset"]()

    def test_all_winning_lines(self):
        lines = [[(r,c) for c in range(3)] for r in range(3)]
        lines += [[(r,c) for r in range(3)] for c in range(3)]
        lines += [[(i,i) for i in range(3)], [(i,2-i) for i in range(3)]]
        for line in lines:
            with self.subTest(line=line):
                ns["reset"]()
                for r,c in line:
                    ns["board"][r][c] = "x"
                self.assertTrue(ns["check_winner"]())
                self.assertEqual(ns["winner"], "x")
                self.assertEqual(set(ns["win_cells"]), set(line))

    def test_empty_board(self):
        self.assertFalse(ns["check_winner"]())
        self.assertFalse(ns["is_full"]())

    def test_draw(self):
        ns["board"] = [["x","o","x"],["x","o","o"],["o","x","x"]]
        self.assertTrue(ns["is_full"]())
        self.assertFalse(ns["check_winner"]())

    def test_reset(self):
        ns["board"][0][0] = "o"
        ns["player"] = "o"
        ns["game_over"] = True
        ns["reset"]()
        self.assertEqual(ns["board"], [[""]*3 for _ in range(3)])
        self.assertEqual(ns["player"], "x")
        self.assertFalse(ns["game_over"])
