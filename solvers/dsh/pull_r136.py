"""Pull the new R82 kernels/datasets into D:\\space\\codex\\data\\wb_r136."""
import concurrent.futures
import sys
import time
from pathlib import Path
from kaggle.api.kaggle_api_extended import KaggleApi

ROOT = Path(r'D:\space\codex\data\wb_r136')
K = [x.strip() for x in (ROOT / 'kernels.txt').read_text(encoding='utf-8').splitlines() if x.strip()]
D = [x.strip() for x in (ROOT / 'datasets.txt').read_text(encoding='utf-8').splitlines() if x.strip()]
for name in ('kernels', 'datasets'):
    (ROOT / name).mkdir(parents=True, exist_ok=True)


def one(ref, kind):
    out = ROOT / ('kernels' if kind == 'k' else 'datasets') / ref.replace('/', '__')
    out.mkdir(parents=True, exist_ok=True)
    err = ''
    for attempt in range(3):
        try:
            api = KaggleApi()
            api.authenticate()
            if kind == 'k':
                api.kernels_output(ref, path=str(out), force=True)
            else:
                api.dataset_download_files(ref, path=str(out), unzip=True, force=True)
            n = sum(1 for p in out.rglob('*') if p.is_file() and p.stat().st_size > 0)
            if n > 0:
                return (kind, ref, 'OK', n)
            err = 'no files'
        except Exception as exc:  # noqa: BLE001
            err = str(exc).replace('\n', ' ')[:160]
        time.sleep(2)
    return (kind, ref, 'FAIL', err)


if __name__ == '__main__':
    with concurrent.futures.ThreadPoolExecutor(max_workers=5) as ex:
        futs = [ex.submit(one, r, 'k') for r in K] + [ex.submit(one, r, 'd') for r in D]
        for f in concurrent.futures.as_completed(futs):
            print(f.result(), flush=True)













