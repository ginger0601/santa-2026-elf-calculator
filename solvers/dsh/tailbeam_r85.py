"""Wider/deeper tail-resynthesis beam on the 24 top merged-gap puzzles (base 124117).

Same task definition as WorkBuddy's R29 tailbeam (max tail 8, beam 64, depth 4,
0 wins / 88 s), but beam=256 and max depth 6 (only tails k=2..7 have remaining
targets <= k-1 on these puzzles).  Each trial has a soft time budget so a hard
state cannot block the batch.  Any strict shorter valid result is recorded.
"""
import json
import sys
import time
from pathlib import Path

ROOT = Path(r'D:\space\codex')
REPO = Path(r'D:\Users\lenovo\Documents\deepseek-harness\default-workspace\santa-2026-elf-calculator')
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(REPO))
import frontier  # noqa: E402

OUT = ROOT / 'data' / 'dsh_r85' / 'tailbeam_wide'
OUT.mkdir(parents=True, exist_ok=True)
BASE = REPO / 'submissions' / 'local-verified-124117' / 'candidate.csv'
BEAM = 256
DEPTH = 6
MAX_TAIL = 8
PER_TRIAL_SEC = 8.0


def apply_op(op, a, b):
    if op == '+':
        return a + b
    if op == '*':
        return a * b
    if op == '-':
        return a - b if a > b else None
    if b != 0 and a % b == 0:
        return a // b
    return None


def prefix_state(puzzle, prefix):
    regs = puzzle['start'] + [None] * (48 - len(puzzle['start']))
    vals = set(puzzle['start'])
    for op, i, j, d in prefix:
        v = apply_op(op, regs[i], regs[j])
        if v is None or not 1 <= v <= puzzle['limit']:
            raise ValueError('bad prefix')
        regs[d] = v
        vals.add(v)
    return regs, vals


def helpers_for(target, valset):
    hs = set()
    for a in valset:
        hs.add(target + a)
        if target > a:
            hs.add(target - a)
        if a > target:
            hs.add(a - target)
        if target % a == 0:
            hs.add(target // a)
        if a and a % target == 0:
            hs.add(a // target)
        hs.add(target * a)
    return hs


def gen_moves(regs, wanted, limit):
    rep = {}
    for idx, v in enumerate(regs):
        if v is not None and v not in rep:
            rep[v] = idx
    vals = list(rep)
    for w in wanted:
        if not 1 <= w <= limit:
            continue
        for a in vals:
            ia = rep[a]
            b = w - a
            if b in rep:
                yield ('+', ia, rep[b], w)
            b = a - w
            if b > 0 and b in rep:
                yield ('-', ia, rep[b], w)
            if w % a == 0:
                b = w // a
                if b in rep:
                    yield ('*', ia, rep[b], w)
            if a % w == 0:
                b = a // w
                if b and b in rep:
                    yield ('/', ia, rep[b], w)


def shortest_tail(puzzle, regs0, covered0, max_depth, beam=64, deadline=None):
    goals = puzzle['goal'] - covered0
    if not goals:
        return []
    limit = puzzle['limit']
    layer = [(tuple(regs0), frozenset(covered0), ())]
    for depth in range(1, max_depth + 1):
        nxt = []
        seen = set()
        for regs, cov, path in layer:
            if deadline is not None and time.perf_counter() > deadline:
                return None
            unc = goals - cov
            valset = {v for v in regs if v is not None}
            wanted = set(unc)
            if depth < max_depth:
                for t in unc:
                    wanted |= helpers_for(t, valset)
            free = next((idx for idx, v in enumerate(regs) if v is None), None)
            for op, ia, ib, v in gen_moves(regs, wanted, limit):
                dests = [ia]
                if ib != ia:
                    dests.append(ib)
                if free is not None:
                    dests.append(free)
                for d in dests:
                    nr = list(regs)
                    nr[d] = v
                    ncov = cov | ({v} if v in unc else frozenset())
                    npath = path + ((op, ia, ib, d),)
                    if goals <= ncov:
                        return list(npath)
                    key = (tuple(nr), ncov)
                    if key in seen:
                        continue
                    seen.add(key)
                    nxt.append((tuple(nr), ncov, npath))
                    if len(nxt) >= beam:
                        break
                if len(nxt) >= beam:
                    break
            if len(nxt) >= beam:
                break
        layer = nxt
        if not layer:
            break
    return None


def main():
    puz = frontier.load_puzzles(REPO / 'data' / 'puzzles.csv')
    bank = frontier.read_bank(BASE, puz)
    ids = json.load(open(ROOT / 'data' / 'dsh_r84' / 'triwalk_long' / 'targets.json', encoding='utf-8'))
    wins = {}
    trials = 0
    timeouts = 0
    t0 = time.time()
    detail = []
    for pid in ids:
        prog = bank[pid]
        p = puz[pid]
        n = len(prog)
        for k in range(2, min(MAX_TAIL, n - 1) + 1):
            a = n - k
            regs, vals = prefix_state(p, prog[:a])
            remaining = len(p['goal'] - vals)
            if remaining == 0:
                cand = list(prog[:a])
            else:
                if remaining > k - 1 or k - 1 > DEPTH:
                    continue
                trials += 1
                ts = time.time()
                tail = shortest_tail(p, regs, vals, k - 1, BEAM, deadline=time.perf_counter() + PER_TRIAL_SEC)
                dt = round(time.time() - ts, 2)
                if tail is None:
                    timeouts += 1
                    detail.append({'id': pid, 'k': k, 'remaining': remaining, 'sec': dt, 'result': 'none_or_timeout'})
                    continue
                detail.append({'id': pid, 'k': k, 'remaining': remaining, 'sec': dt, 'result': f'tail_len={len(tail)}'})
                cand = [list(x) for x in prog[:a]] + [list(x) for x in tail]
            try:
                frontier.replay(p, cand)
            except Exception:
                continue
            if len(cand) < n:
                wins[pid] = cand
                print('WIN', pid, n, '->', len(cand), 'tail k', k, flush=True)
                break
        print('done', pid, 'trials_so_far', trials, 'wins', list(wins), 'elapsed', round(time.time() - t0, 1), flush=True)
    summary = {'base': str(BASE), 'beam': BEAM, 'depth': DEPTH, 'max_tail': MAX_TAIL,
               'per_trial_sec': PER_TRIAL_SEC, 'trials': trials, 'none_or_timeout': timeouts,
               'wins': {k: {'old': len(bank[k]), 'new': len(v)} for k, v in wins.items()},
               'elapsed': round(time.time() - t0, 1), 'detail': detail}
    (OUT / 'summary.json').write_text(json.dumps(summary, indent=1), encoding='utf-8')
    if wins:
        (OUT / 'wins.json').write_text(json.dumps(wins), encoding='utf-8')
    print('DONE', summary, flush=True)


if __name__ == '__main__':
    main()
