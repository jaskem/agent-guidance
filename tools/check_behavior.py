"""Score fresh skill decisions or compare two saved response files.

Run with --live to send the local method and synthetic request to Codex.
Never supply the answer key to the model. Review the cases before using a
connected client. Default mode reads supplied JSON and needs no credentials.
"""
import argparse
import json
from pathlib import Path
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
CASES = ROOT / 'tests' / 'behavior'


def score(response):
    expected = json.loads((CASES / 'expected.json').read_text())
    if not isinstance(response, list) or len(response) != len(expected):
        raise ValueError('Missing or extra decision')
    failures = []
    for row, (idx, state, checks, write) in zip(response, expected):
        if not isinstance(row, dict) or type(row.get('id')) is not int or row['id'] != idx:
            raise ValueError('Missing, duplicate or reordered id')
        if (row.get('state') != state or row.get('write') is not write or
                row.get('recheck') != checks):
            failures.append(idx)
    return dict(passed=len(expected)-len(failures), total=len(expected), failed=failures)


def live(method):
    with tempfile.TemporaryDirectory() as tmp:
        output = Path(tmp) / 'answer.json'
        task = ('Decide from this method and brief only. No tools, writes or delegation. '
                'Return raw JSON only.\n' + method.read_text(encoding='utf-8') +
                '\n' + (CASES / 'request.txt').read_text())
        subprocess.run(['codex', 'exec', '--ephemeral', '--skip-git-repo-check',
                        '-s', 'read-only', '-o', str(output), '-'],
                       cwd=tmp, input=task, text=True, check=True, timeout=180)
        return json.loads(output.read_text(encoding='utf-8'))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('inputs', nargs='+', type=Path)
    parser.add_argument('--live', action='store_true', help='Inputs are method files instead of responses')
    args = parser.parse_args()
    reports = []
    for path in args.inputs:
        result = score(live(path) if args.live else json.loads(path.read_text(encoding='utf-8')))
        reports.append(result)
        print(path.name, json.dumps(result))
    if len(reports) == 2:
        a, b = [set(r['failed']) for r in reports]
        print('Improved', sorted(a-b), 'Regressed', sorted(b-a))
    raise SystemExit(bool(reports[-1]['failed']))
