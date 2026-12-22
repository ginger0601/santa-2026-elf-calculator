import json
import sys
import time
from kaggle.api.kaggle_api_extended import KaggleApi

ref = 'jiangyunsheng0601/santa-2026-dsh-gpu-02'
api = KaggleApi(); api.authenticate()
last = None
t0 = time.time()
for i in range(120):
    try:
        st = api.kernels_status(ref)
        try:
            d = json.loads(str(st))
            s = d.get('status', str(st))
        except Exception:
            s = str(st)
    except Exception as exc:  # noqa: BLE001
        s = 'ERR ' + str(exc)[:80]
    if s != last:
        print(round(time.time() - t0), s, flush=True); last = s
    if s not in ('QUEUED', 'RUNNING') and not str(s).startswith('ERR'):
        break
    time.sleep(30)
print('final', last, flush=True)
