"""Small arithmetic controls independent of Kaggle files and CUDA."""
import unittest

from frontier import peak_live, replay
from splice import recipes
from tail_join import certify, repack, variants, windows


class JoinTests(unittest.TestCase):
    def setUp(self):
        # Both goals share 5. The program spends eight more steps to reach 21.
        self.puzzle = {"start":[2,3], "goal":{5,21}, "limit":100}
        self.parent = [["+",0,1,2]] + [["+",2,0,2] for _ in range(8)]
        self.graph = recipes(self.puzzle, self.parent)

    def test_exclusive_window_keeps_shared_value(self):
        replay(self.puzzle, self.parent)
        self.assertEqual(list(windows(self.puzzle, self.graph)), [(21,{2,3,5},8)])

    def test_certify_requires_reachable_shorter_program(self):
        params = self.puzzle, self.parent, 21, {2,3,5}
        short = certify(*params, [], [], [7,21], 12)
        self.assertLess(len(short), len(self.parent))
        self.assertTrue({5,21} <= replay(self.puzzle, short))
        self.assertIsNone(certify(*params, [], [], [21], 12))
        self.assertIsNone(certify(*params, [], [], list(range(7,22,2)), 12))
        self.assertIsNone(certify(*params, [], [5], [7,21], 12))

    def test_equivalent_middle_value(self):
        # 2+3+3 = 2+(3+3) = 8. Keep the goal while exchanging 5 for 6.
        puzzle = {"start":[2,3], "goal":{8,21}, "limit":100}
        table = variants(puzzle, {2,3,5,8}, 21, 1)
        self.assertIn(({6},{5}), table[6])
        self.assertNotIn(21, table)

    def test_repack_respects_precedence_and_liveness(self):
        trial = repack(self.puzzle, self.graph, list(reversed(self.graph)))
        self.assertTrue(self.puzzle["goal"] <= replay(self.puzzle,trial))
        self.assertLessEqual(peak_live(trial),48)
        cyclic = {5:("+",2,21), 21:("+",3,5)}
        self.assertIsNone(repack(self.puzzle, cyclic, []))


if __name__ == "__main__":
    unittest.main()
