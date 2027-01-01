"""Local, data-independent controls for closure accounting and R103 assembly."""
import sys
import unittest
from collections import Counter
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

import frontier
import splice
from solvers import closure_cost as cc

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "solvers" / "dsh"))
import cut_rejoin as cut
import joint_recon as joint


class ClosureTests(unittest.TestCase):
    def test_two_goals_share_one_new_multiply(self):
        p = dict(start=[101, 139, 167, 199], limit=10**9, goal={101*139*167, 101*139*199})
        prog = [["*", 0, 2, 4], ["*", 4, 1, 5], ["*", 0, 3, 6], ["*", 6, 1, 7]]
        cfg = dict(cpu_seconds=3, max_states=8, depth=2, seed=241224, fanout=2)
        for arm in ("A", "B"):
            stats, new = cc.search(p, prog, arm, cfg)
            self.assertEqual(stats["best"], 3)
            self.assertIn(101*139, frontier.replay(p, new))
            self.assertLessEqual(frontier.peak_live(new), 48)

    def test_shared_neutral(self):
        p = dict(start=[101, 139, 167, 334, 202], limit=10**9, goal={101*139*167, 101*139*334})
        pool = frozenset(p["start"]) | p["goal"] | {101*139}
        _, swaps = cc.moves(p, pool, 1)
        lost = next(-m for m, _, h, v in swaps if h == 139*167 and v == 101*139)
        self.assertEqual((cc.neutral_cost("A", lost), cc.neutral_cost("B", lost)), (2, 1))
        graph = cc.closure(p, pool - {101*139} | {139*167}, {})
        self.assertEqual(len(graph), 3)
        self.assertTrue(all(cut.depends(graph, t, 139*167) for t in p["goal"]))

    def test_missing_source_and_cycle(self):
        p = dict(start=[2, 3], limit=1000, goal={71, 73})
        cycle = {71: ("-", 73, 2), 73: ("+", 71, 2)}
        self.assertIsNone(cc.closure(p, {2, 3, 71, 73}, cycle))

    def test_overwrite_destination_and_pruning(self):
        p = dict(start=[2, 3], limit=100, goal={5})
        g = cc.closure(p, {2, 3, 5, 6}, {5: ("+", 2, 3), 6: ("*", 2, 3)})
        self.assertEqual(set(g), {5})
        trial = cc.place(p, g, (), True, Counter())
        self.assertEqual(len(trial), 1)
        self.assertEqual(frontier.peak_live(trial), 2)

    def test_repeated_values_require_instance_graph(self):
        with self.assertRaisesRegex(ValueError, "Instance"):
            cc.search(dict(start=[2, 3], goal={5}, limit=100),
                      [["+", 0, 1, 2], ["+", 0, 1, 3]], "A", {"cpu_seconds": 3})

    def test_reverse_and_exact_operands(self):
        recipes = list(cut.directed_ops(5, 20, 50))
        self.assertIn((("-", 20, 5), 15), recipes)
        self.assertIn((("/", 20, 5), 4), recipes)
        for a in range(1, 16):
            for b in range(1, 16):
                for rr, result in cut.directed_ops(a, b, 100):
                    self.assertEqual(joint.val_of_op(*rr, 100), result)
                    if rr[0] == "/":
                        self.assertEqual(rr[1] % rr[2], 0)

    def test_rewrite_at_internal_node_and_all_witnesses(self):
        dag = SimpleNamespace(nv=[3, 9, 81])
        c = dict(rec={5: ("+", 2, 3), 9: ("+", 5, 4), 81: ("*", 9, 9)}, K={2,3,4,5,9,81})
        opt = dict(old_e=5, z=7, o=1, P=81, z_recipe=("+", 3, 4), o_new_recipe=("+", 7, 2))
        graph, _, _ = cut.rewrite_base(c, opt, dag)
        self.assertEqual(graph[81], c["rec"][81])
        self.assertEqual(graph[9], ("+", 7, 2))
        tab = SimpleNamespace(zmap={7: [opt]}, S_sum={6: [(3, 3), (2, 4)]}, M={8: [(2, 4), (1, 8)]})
        wit = dict(h_is_z=True, h=7, m=2, s=6, p=8, stage="base")
        self.assertEqual(len(list(cut.witnesses(dag, c, tab, wit, "B"))), 4)

    def test_scheduler_recovers_after_exception(self):
        p = dict(start=[2, 3], limit=100, goal={5})
        dag = SimpleNamespace(p=p, nv=[2,3,5])
        valid = [["+", 0, 1, 2]]
        with patch.object(splice, "schedule", side_effect=[RuntimeError("first"), valid]):
            out, trials = joint.schedule_graph(dag, {5: ("+", 2, 3)}, [])
        self.assertEqual(out, valid)
        self.assertIn("exception", trials[0][1])


if __name__ == "__main__":
    unittest.main()
