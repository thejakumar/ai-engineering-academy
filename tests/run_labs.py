"""Run complete local labs in isolated subprocesses; never run optional model downloads."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import subprocess, sys, json, os
root = Path(__file__).resolve().parents[1]
files = sorted((root / 'labs').glob('module-*.py'))
files += [root/'labs/day16_movie_recommender.py', root/'labs/day16_knn_digits.py']
env = dict(os.environ, OMP_NUM_THREADS='1', OPENBLAS_NUM_THREADS='1', MKL_NUM_THREADS='1')
def run(file):
    try:
        p = subprocess.run([sys.executable, str(file)], cwd=root, env=env, text=True, capture_output=True, timeout=120)
        return {'lab': file.name, 'passed': p.returncode == 0, 'output': (p.stdout+p.stderr).strip()}
    except Exception as exc:
        return {'lab': file.name, 'passed': False, 'output': str(exc)}
with ThreadPoolExecutor(max_workers=2) as pool:
    results = list(pool.map(run, files))
for r in results:
    print(('PASS ' if r['passed'] else 'FAIL ') + r['lab'], flush=True)
    if not r['passed']: print(r['output'], flush=True)
out=root/'test-results';out.mkdir(exist_ok=True)
(out/'labs.json').write_text(json.dumps(results,indent=2),encoding='utf-8')
print(f"{sum(r['passed'] for r in results)}/{len(results)} labs passed",flush=True)
sys.exit(0 if all(r['passed'] for r in results) else 1)
