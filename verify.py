"""Run NetLogo 7.0.4 headlessly and validate aggregate scenario outcomes."""
import argparse
import csv
import math
import subprocess
import tempfile
from pathlib import Path
from shutil import copyfile

ROOT = Path(__file__).resolve().parent


def run(home, measured):
    name = 'WattShare-RealData' if measured else 'WattShare'
    java = home / 'runtime/bin/java.exe'
    if not java.exists():
        java = home / 'runtime/bin/java'
    command = [str(java), '-Xmx768m', '-Djava.awt.headless=true',
               '-Dfile.encoding=UTF-8', f'-Dnetlogo.extensions.dir={home / "extensions"}',
               f'-Dnetlogo.models.dir={home / "models"}', '-classpath',
               str(home / 'app/netlogo-7.0.4.jar'), 'org.nlogo.headless.Main']
    expected = (1680.722, 1657.192) if measured else (964.854444, 786.123463)
    with tempfile.TemporaryDirectory() as folder:
        base = Path(folder)
        for d in ['model', 'data', 'results']:
            (base / d).mkdir()
        model = base / 'model' / (name + '.nlogox')
        copyfile(ROOT / 'model' / model.name, model)
        if measured:
            file = 'data/household-hourly.csv'
            copyfile(ROOT / file, base / file)
        for exp, count in [('matched48', 2), ('edge48', 8), ('compareButton', 1)]:
            output = base / 'results' / (exp + '.csv')
            subprocess.run(command + ['--model', str(model), '--experiment', exp,
                           '--table', str(output), '--threads', '1'], check=True, timeout=180)
            with output.open(encoding='utf-8-sig') as stream:
                rows = list(csv.DictReader(stream.readlines()[6:]))
            if len(rows) != count or any(not 0 <= float(r['max-balance-error']) < 1e-8 for r in rows):
                raise ValueError(f'{exp} count or energy balance failed')
            if exp == 'matched48':
                by_mode = {r['trading?']: r for r in rows}
                off, on = by_mode['false'], by_mode['true']
                for field in ('total-demand', 'total-generated'):
                    close(off[field], on[field])
                for row, value in zip([off, on], expected):
                    close(row['total-grid'], value)
                    close(row['[step]'], 48)
                    close(row['scenario-seed'], 42)
                close(off['total-peer'], 0)
            if exp == 'compareButton':
                close(rows[0]['without-grid'], expected[0])
                close(rows[0]['with-grid'], expected[1])
                close(rows[0]['avoided-grid'], expected[0] - expected[1])
            print(name, exp, len(rows), 'passed')


def close(actual, expected):
    if not math.isclose(float(actual), float(expected), rel_tol=0, abs_tol=0.000002):
        raise ValueError(f'{actual} does not match {expected}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('netlogo', type=Path)
    parser.add_argument('--measured', action='store_true')
    args = parser.parse_args()
    run(args.netlogo.resolve(), args.measured)
