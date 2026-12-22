"""Rough-start selector for slow-cooling (Bibi, 2026-12-22).

Premise (public record, JDHK01/santa_2026_elf_calculator docs/research_state.md,
HEAD 5f20647; fleongg slow-cooling engine, Apache-2.0): the grand-canonical
value-set annealer rarely moves from a record program; it produces wins from
rough independent starts (+7-23% longer than frontier, <35% shared helpers).
Our gc batches so far seeded from incumbent/donor and ran 240-360s on hint-gap
puzzles, yielding 0 wins in recent rounds. This selector picks, per puzzle,
pool programs meeting the rough-start criteria so WorkBuddy can feed them to
the existing gc engine with longer jobs. Synthetic self-test only proves the
selection logic, not real-puzzle gain.

Input records: dicts with puzzle_id, length, values (iterable of ints produced),
program (opaque, passed through). Incumbent: dict puzzle_id -> (length, values).
"""
from __future__ import annotations

def helper_overlap(values, incumbent_values):
    v, inc = set(values), set(incumbent_values)
    if not v:
        return 1.0
    return len(v & inc) / len(v)

def select_rough_starts(pool, incumbent, lo=1.07, hi=1.23, max_overlap=0.35, per_puzzle=4):
    """Return {puzzle_id: [records]} meeting length band + overlap cap,
    ranked by overlap ascending then length ascending (most independent first)."""
    out = {}
    for rec in pool:
        pid = rec["puzzle_id"]
        if pid not in incumbent:
            continue
        inc_len, inc_vals = incumbent[pid]
        if not (lo * inc_len <= rec["length"] <= hi * inc_len):
            continue
        ov = helper_overlap(rec["values"], inc_vals)
        if ov >= max_overlap:
            continue
        out.setdefault(pid, []).append((ov, rec["length"], rec))
    return {pid: [r for _, _, r in sorted(v, key=lambda t: (t[0], t[1]))[:per_puzzle]]
            for pid, v in out.items()}

def _selftest():
    inc = {"p1": (100, set(range(100))), "p2": (200, set(range(200)))}
    pool = [
        {"puzzle_id": "p1", "length": 110, "values": set(range(1000, 1030)) | set(range(10)), "program": "A"},  # ov .25 keep
        {"puzzle_id": "p1", "length": 105, "values": set(range(2000, 2040)), "program": "B"},  # too short (<107)
        {"puzzle_id": "p1", "length": 130, "values": set(range(3000, 3040)), "program": "C"},  # too long (>123)
        {"puzzle_id": "p1", "length": 115, "values": set(range(90)), "program": "D"},  # overlap 1.0 reject
        {"puzzle_id": "p1", "length": 120, "values": set(range(4000, 4040)), "program": "E"},  # ov 0 keep, ranks first
        {"puzzle_id": "p2", "length": 230, "values": set(range(5000, 5040)) | set(range(20)), "program": "F"},  # ov 1/3 keep
        {"puzzle_id": "pX", "length": 110, "values": set(range(6000, 6040)), "program": "G"},  # unknown puzzle
    ]
    sel = select_rough_starts(pool, inc)
    assert [r["program"] for r in sel["p1"]] == ["E", "A"], sel
    assert [r["program"] for r in sel["p2"]] == ["F"], sel
    assert "pX" not in sel
    print("rough_start_select selftest OK:", {k: [r["program"] for r in v] for k, v in sel.items()})

if __name__ == "__main__":
    _selftest()
