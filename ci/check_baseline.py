"""Check imported public baseline bytes, independent of platform."""
from hashlib import sha256
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
lines = (ROOT / 'ci/baseline.sha256').read_text(encoding='utf-8').splitlines()
assert lines, 'Empty baseline manifest'
for line in lines:
    expected, path = line.split('  ', 1)
    actual = sha256((ROOT / path).read_bytes()).hexdigest()
    if actual != expected:
        raise SystemExit(f'Baseline hash mismatch: {path}')
print(f'{len(lines)} imported baseline hashes OK')
