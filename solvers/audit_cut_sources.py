"""Replay R103 source operands without rerunning the arithmetic search."""
from collections import Counter
from pathlib import Path
import argparse
import json
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "solvers" / "dsh"), str(ROOT)]
import frontier
import joint_recon as joint
import cut_rejoin as cut


def audit(pz, parents, ids):
    counts = Counter()
    keys = []
    for pid in ids:
        dag = joint.Dag(pz[pid], parents[pid])
        for row in cut.scan_cuts(dag):
            options, numbers = cut.z_options(dag, row, dag.goal_set)
            counts["cuts"] += 1
            counts["z"] += len(numbers)
            for z, variants in sorted(options.items()):
                keys.append([pid, row["Q"], row["t"], z])
                valid = 0
                for opt in variants:
                    counts["options"] += 1
                    wrong_z = joint.val_of_op(*opt["z_recipe"], dag.lim) != z
                    wrong_o = joint.val_of_op(*opt["o_new_recipe"], dag.lim) != dag.nv[opt["o"]]
                    counts["wrong_z"] += int(wrong_z)
                    counts["wrong_o"] += int(wrong_o)
                    counts["wrong_either"] += int(wrong_o or wrong_z)
                    valid += int(not (wrong_z or wrong_o))
                counts["z_without_valid_option"] += int(valid == 0)
    return counts, keys


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", type=Path, required=True)
    ap.add_argument("--puzzles", type=Path, required=True)
    args = ap.parse_args()
    pz = frontier.load_puzzles(args.puzzles)
    bank = frontier.read_bank(args.base, pz)
    if frontier.digest(args.base) != "1fa96eda6929f95b7d019af155b603ddcdf237380da462833d4f728885ead23d":
        raise ValueError("R103 requires the 123878 parent")
    ids = json.loads((ROOT / "work/JOINT_CUT_R105_SUMMARY.json").read_text(encoding="utf8"))["ids"]
    counts, _ = audit(pz, bank, ids)
    print(json.dumps(counts))
    if (counts["cuts"], counts["z"], counts["wrong_either"]) != (51, 1589, 0):
        raise RuntimeError("R103 source replay failed")


if __name__ == "__main__":
    main()
