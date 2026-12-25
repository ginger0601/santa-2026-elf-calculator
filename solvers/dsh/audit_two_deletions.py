"""Two-deletions one-shared-repair audit on the full 1,000 current programs (R108).

New variant: public notebook avazaku/elf-calc-two-deletions-one-shared-repair tested
two deletions + one new shared integer only on the five shortest programs from the
123,798 wave (32,418 pairs / 8,094 checks, 0 hits).  Here we run the same direction on
all 1,000 programs of the current 123,796 parent, using rewrite.audit (direct single
deletion + two old helpers -> one new h with joint reachability, schedule, replay).
Small synthetic control proves direct=0, simultaneous_tests>0, saved=1 is reachable.
"""
import argparse, json, sys, time, hashlib
from pathlib import Path

REPO = Path(r'D:\Users\lenovo\Documents\deepseek-harness\default-workspace\santa-2026-elf-calculator')
WORK = Path(r'D:\Users\lenovo\Documents\deepseek-harness\default-workspace\santa-2026-dsh-work')
sys.path.insert(0, str(REPO)); sys.path.insert(0, str(WORK))
import frontier, rewrite

BASE = REPO / 'submissions' / 'local-verified-123796' / 'candidate.csv'


def selftest():
    # direct deletion control: 3 -> 1
    p2 = {'id': 'syn_direct', 'start': [2, 3], 'limit': 1000, 'goal': {6}}
    prog2 = [['+', 0, 1, 2], ['*', 0, 1, 3]]
    st2, b2 = rewrite.audit(p2, prog2)
    # two-deletion one-shared-repair positive: direct=0, 4 -> 3 via shared h=15
    p = {'id': 'syn_2del', 'start': [2, 4, 5, 10], 'limit': 500, 'goal': {13, 60}}
    prog = [['*', 0, 1, 4], ['*', 2, 3, 5], ['+', 4, 2, 6], ['+', 5, 3, 7]]
    st, best = rewrite.audit(p, prog)
    return {'direct_positive': {'saved': st2['saved'], 'bestlen': len(b2),
                                'replay_ok': frontier.replay(p2, b2) == {2, 3, 6}},
            'two_del_positive': {'stats': st, 'len0': len(prog), 'len1': len(best),
                                 'replay_ok': set(p['goal']) <= set(frontier.replay(p, best)),
                                 'program': best}}


def worker(shard, of, outdir):
    pz = frontier.load_puzzles(REPO / 'data' / 'puzzles.csv')
    bank = frontier.read_bank(BASE, pz)
    ids = sorted(bank)[shard::of]
    rows = []; patch = {}; t0 = time.process_time()
    for i, pid in enumerate(ids):
        st, best = rewrite.audit(pz[pid], bank[pid])
        row = {'id': pid, **st}
        if best is not None and len(best) < len(bank[pid]):
            row['saved'] = len(bank[pid]) - len(best)
            row['best_len'] = len(best)
            patch[pid] = best
        rows.append(row)
    out = outdir / f'shard_{shard}.json'
    out.write_text(json.dumps({'shard': shard, 'of': of, 'cpu_s': round(time.process_time() - t0, 2),
                               'rows': rows,
                               'patch': patch}, ensure_ascii=False), encoding='utf-8')
    print('shard', shard, 'done', len(rows), 'cpu', round(time.process_time() - t0, 2), 'saved', len(patch), flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--selftest', action='store_true'); ap.add_argument('--shard', type=int); ap.add_argument('--of', type=int, default=8)
    ap.add_argument('--outdir', default=r'D:\space\codex\data\dsh_r108\two_del_audit')
    a = ap.parse_args()
    if a.selftest:
        r = selftest(); print(json.dumps(r, ensure_ascii=False));
        Path(a.outdir).mkdir(parents=True, exist_ok=True)
        (Path(a.outdir) / 'selftest.json').write_text(json.dumps(r, indent=1), encoding='utf-8'); return
    worker(a.shard, a.of, Path(a.outdir))


if __name__ == '__main__':
    main()
