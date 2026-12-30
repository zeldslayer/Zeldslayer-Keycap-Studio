"""Run existing tests and benchmarks without mixing diagnostic counts."""
import os
from pathlib import Path
import subprocess
import sys
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
MOTOR = ROOT / 'motor'
OUTPUT = ROOT / 'ci-results'
OUTPUT.mkdir(exist_ok=True)
ENV = dict(os.environ, PYTHONUTF8='1', PYTHONIOENCODING='utf-8')
failures = []


def run(name, args):
    result = subprocess.run([sys.executable, *args], cwd=MOTOR, env=ENV,
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    (OUTPUT / f'{name}.txt').write_bytes(result.stdout)
    print(result.stdout.decode('utf-8', errors='replace'), flush=True)
    if result.returncode:
        failures.append(f'{name}: exit {result.returncode}')
    return result.stdout.decode('utf-8', errors='replace')


def check_tests(name, args, expected):
    report = OUTPUT / f'{name}.xml'
    if report.exists():
        report.unlink()
    run(name, ['-m', 'pytest', '-q', *args, f'--junitxml={report}'])
    if not report.exists():
        failures.append(f'{name}: no XML report')
        return
    suites = ET.parse(report).getroot().iter('testsuite')
    totals = {key: 0 for key in ('tests', 'failures', 'errors', 'skipped')}
    for suite in suites:
        for key in totals:
            totals[key] += int(suite.attrib.get(key, 0))
    if totals != dict(tests=expected, failures=0, errors=0, skipped=0):
        failures.append(f'{name}: expected {expected} passes, actual {totals}')


def non_timing_rows(text):
    return [tuple(field.strip() for field in line.split('|')[:-2])
            for line in text.splitlines() if '|' in line]


run('environment', ['report_environment.py'])
run('pip-check', ['-m', 'pip', 'check'])
run('pip-freeze', ['-m', 'pip', 'freeze', '--all'])
check_tests('regression', [], 292)
check_tests('diagnostics', ['tests/AC01-AC10_diagnostico.py',
                            'tests/AC04b-AC10bc_diagnostico.py'], 13)
comparison = []
for script, reference, count in [
    ('benchmark_geometry.py', 'BENCHMARK-v2.7-BASE-LINUX.txt', 5),
    ('benchmark_geometry_v06.py', 'BENCHMARK-v2.7-ROT-LINUX.txt', 7),
    ('benchmark_arc_guard.py', 'BENCHMARK-ARC-GUARD-v2.7-LINUX.txt', 17),
]:
    actual = non_timing_rows(run(script[:-3], [script]))
    expected = non_timing_rows((MOTOR / reference).read_text(encoding='utf-8'))
    matching = len(actual) == len(expected) == count + 1 and actual == expected
    comparison.append(f'{script}: {count} expected cases; match={matching}')
    if not matching:
        failures.append(f'{script}: non-timing benchmark mismatch')
        comparison.extend([f'expected={expected!r}', f'actual={actual!r}'])
(OUTPUT / 'benchmark-comparison.txt').write_text('\n'.join(comparison) + '\n', encoding='utf-8')
print('\n'.join(comparison))
(OUTPUT / 'summary.txt').write_text('\n'.join(failures) if failures else 'PASS: 292 ordinary tests, 13 diagnostics, 29 benchmark cases; pip check clean.\n', encoding='utf-8')
if failures:
    raise SystemExit('\n'.join(failures))
