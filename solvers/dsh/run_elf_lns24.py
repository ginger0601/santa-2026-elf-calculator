"""Run public elf_lns (from raunakdey07 124-010 kernel, MIT/unknown; used locally)
on the fixed 24 puzzles from 124007 base, 60 CPU s each, 8 parallel.
Compiled binary: data/dsh_elf_lns/elf_lns.exe; inputs puzzles24.txt/cand24.txt.
"""
import concurrent.futures, json, subprocess, sys, time
from pathlib import Path

REPO = Path(r'D:\Users\lenovo\Documents\deepseek-harness\default-workspace\santa-2026-elf-calculator')
DIR = Path(r'D:\space\codex\data\dsh_elf_lns')
OUT = DIR / 'run24'
SECS = 60
sys.path.insert(0, str(REPO))
import frontier  # noqa: E402


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    pz = frontier.load_puzzles(REPO / 'data' / 'puzzles.csv')
    bank = frontier.read_bank(REPO / 'submissions' / 'local-verified-124007' / 'candidate.csv', pz)
    ids = json.loads(Path(r'D:\space\codex\data\wb_rough_r72\selection_r72.json').read_text(encoding='utf-8'))['summary']['puzzles']

    def one(i):
        outp = OUT / f'{ids[i]}.out'
        logp = OUT / f'{ids[i]}.log'
        with logp.open('w', encoding='utf-8') as lf:
            subprocess.run([str(DIR / 'elf_lns.exe'), str(DIR / 'puzzles24.txt'), str(DIR / 'cand24.txt'),
                            str(outp), str(SECS), str(i), str(i + 1)], stdout=lf, stderr=subprocess.STDOUT)
        return i

    t0 = time.time()
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
        for i in ex.map(one, range(len(ids))):
            pass
    wins = {}
    rows = []
    for i, pid in enumerate(ids):
        p = OUT / f'{pid}.out'
        prog = None
        if p.exists() and p.read_text(encoding='utf-8', errors='replace').strip():
            line = p.read_text(encoding='utf-8', errors='replace').strip().splitlines()[0]
            # format: id len [json...]
            sp = line.split(' ', 2)
            try:
                cand = json.loads(sp[2])
                frontier.replay(pz[pid], cand)
                L = len(cand)
                rows.append({'id': pid, 'old': len(bank[pid]), 'new': L})
                if L < len(bank[pid]):
                    wins[pid] = cand
                    print('WIN', pid, len(bank[pid]), '->', L, flush=True)
            except Exception as exc:
                rows.append({'id': pid, 'old': len(bank[pid]), 'err': str(exc)[:120]})
        else:
            rows.append({'id': pid, 'old': len(bank[pid]), 'err': 'no_output'})
    summary = {'secs': SECS, 'ids': ids, 'wins': {k: {'old': len(bank[k]), 'new': len(v)} for k, v in wins.items()},
               'rows': rows, 'wall': round(time.time() - t0, 1)}
    (OUT / 'summary.json').write_text(json.dumps(summary, indent=1), encoding='utf-8')
    if wins:
        (OUT / 'wins.json').write_text(json.dumps(wins), encoding='utf-8')
    print('DONE wins', summary['wins'], 'wall', summary['wall'], flush=True)


if __name__ == '__main__':
    main()
