"""Merge public per-puzzle length hints and compare them with a local candidate.

The team keeps two independent public length signals:
  * data/watch/hints_all.csv  (columns include id, reported_min), and
  * liuzewen123/santa-2026-lengths-124053 (id, length).
A hint is useful only when it is strictly below the current candidate length.
Run from the repository root, for example:

    python solvers/dsh/hint_union.py \
        --candidate submissions/local-verified-124168/candidate.csv \
        --lengths path/to/liuzewen-lengths/lengths.csv \
        --hints-all path/to/hints_all.csv \
        --out work/DSH_HINT_GAPS_124168.md
"""
import argparse
import csv
import json
from collections import Counter
from pathlib import Path
from typing import Dict, Iterable, Set


def read_length_hints(path: Path, column: str) -> Dict[str, int]:
    hints: Dict[str, int] = {}
    with path.open(encoding="utf-8-sig", newline="") as stream:
        for row in csv.DictReader(stream):
            pid = (row.get("id") or "").strip()
            raw = (row.get(column) or "").strip()
            if pid and raw:
                value = int(raw)
                if value > 0:
                    hints[pid] = min(hints.get(pid, value), value)
    return hints


def read_candidate_lengths(path: Path) -> Dict[str, int]:
    lengths: Dict[str, int] = {}
    with path.open(encoding="utf-8-sig", newline="") as stream:
        for row in csv.DictReader(stream):
            pid = (row.get("id") or "").strip()
            if pid:
                lengths[pid] = len(json.loads(row["program"]))
    if not lengths:
        raise SystemExit(f"no candidate rows in {path}")
    return lengths


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--candidate", type=Path, required=True)
    ap.add_argument("--lengths", type=Path, action="append", required=True,
                    help="length CSV with id + length (or --length-column)")
    ap.add_argument("--length-column", default="length")
    ap.add_argument("--hints-all", type=Path)
    ap.add_argument("--out", type=Path)
    ap.add_argument("--top", type=int, default=40, help="rows in the printed top table")
    args = ap.parse_args()

    base = read_candidate_lengths(args.candidate)
    sources: Dict[str, Dict[str, int]] = {}
    for path in args.lengths:
        sources[path.name] = read_length_hints(path, args.length_column)
    if args.hints_all:
        sources[args.hints_all.name] = read_length_hints(args.hints_all, "reported_min")

    per_source = {}
    for name, hints in sources.items():
        gaps = {pid: base[pid] - hints[pid] for pid in base
                if pid in hints and hints[pid] < base[pid]}
        per_source[name] = gaps

    union: Dict[str, int] = {}
    for gaps in per_source.values():
        for pid, gap in gaps.items():
            union[pid] = max(union.get(pid, 0), gap)
    for pid in union:
        union[pid] = max(base[pid] - hints[pid] for hints in sources.values()
                         if pid in hints and hints[pid] < base[pid])

    # Attribute each union gap to the source(s) that supply its minimum.
    attribution: Dict[str, str] = {}
    only_by_source: Dict[str, Set[str]] = {name: set() for name in sources}
    names = list(sources)
    for pid, gap in union.items():
        best_len = base[pid] - gap
        suppliers = [name for name in names if sources[name].get(pid) == best_len]
        attribution[pid] = "+".join(suppliers)
        if len(suppliers) == 1:
            only_by_source[suppliers[0]].add(pid)

    print(f"candidate {args.candidate}: n={len(base)} total={sum(base.values())}")
    for name, gaps in per_source.items():
        print(f"  {name}: n={len(gaps)} sum_gap={sum(gaps.values())} max={max(gaps.values(), default=0)}")
    print(f"union: n={len(union)} sum_gap={sum(union.values())} "
          f"best_if_all_met={sum(base.values()) - sum(union.values())}")
    ordered = sorted(union.items(), key=lambda kv: (-kv[1], kv[0]))

    def table(rows: Iterable[tuple], limit: int | None = None) -> str:
        out = ["| id | current | hint | gap | source |", "|---|---:|---:|---:|---|"]
        for i, (pid, gap) in enumerate(rows):
            if limit is not None and i >= limit:
                break
            out.append(f"| {pid} | {base[pid]} | {base[pid] - gap} | {gap} | {attribution[pid]} |")
        return "\n".join(out)

    lines = [
        "# DSH hint-union audit",
        "",
        f"- candidate: `{args.candidate}` ({len(base)} rows, total **{sum(base.values()):,}**)",
        f"- length signals: " + ", ".join(f"`{n}`" for n in names),
        "",
        "| signal | puzzles with hint < current | gap sum | max gap |",
        "|---|---:|---:|---:|",
    ]
    for name, gaps in per_source.items():
        lines.append(f"| {name} | {len(gaps)} | {sum(gaps.values())} | {max(gaps.values(), default=0)} |")
    lines += [
        f"| union | {len(union)} | {sum(union.values())} | {max(union.values(), default=0)} |",
        "",
        f"Union gap distribution: {dict(sorted(Counter(union.values()).items()))}",
        "Puzzles whose shorter hint is supplied by only one signal: "
        + "; ".join(f"{name}: {len(ids)} puzzles / gap sum {sum(union[k] for k in ids)}"
                    for name, ids in only_by_source.items()) + ".",
        "",
        f"## Top {args.top} union gaps",
        "",
        table(ordered, args.top),
        "",
        "## All union gaps",
        "",
        table(ordered),
        "",
        "Hint lengths are public claims; a gap is not a proof that a program exists at that length. "
        "Only a valid replayed program replaces the current candidate.",
    ]
    text = "\n".join(lines) + "\n"
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(text, encoding="utf-8")
        print("wrote", args.out)
    else:
        print(table(ordered, args.top))


if __name__ == "__main__":
    main()
