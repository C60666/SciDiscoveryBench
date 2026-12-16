"""Compute matched benchmark means from scorer JSONL files, one per generator."""
import argparse
import csv
import sys
from collections import defaultdict
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from scidiscoverybench.core import DIMENSIONS, exact_scores, strict_json


def proposal_scores(subscores):
    """Return exact (total, N, F, V, R), or None for incomplete evidence."""
    # Reuse the CLI's validation of the 16 original one-decimal scores.
    # Never use the CLI's rounded display fields as statistical inputs.
    values = exact_scores(subscores)
    if values['Total'] is None:
        return None
    return tuple(values[k] for k in ('Total', *DIMENSIONS))


def read_run(path):
    pairs = {}
    with path.open(encoding='utf-8-sig') as source:
        for number, line in enumerate(source, 1):
            if not line.strip():
                continue
            row = strict_json(line, decimal_numbers=True)
            if not isinstance(row, dict) or any(
                    not isinstance(row.get(k), str) or not row[k].strip()
                    for k in ('system', 'paper_id')):
                raise ValueError(f'{path}:{number}: expected system and paper_id')
            key = row['system'], row['paper_id']
            if key in pairs:
                raise ValueError(f'{path}:{number}: duplicate system/paper_id')
            if row.get('status') not in ('completed', 'failed', 'prepared'):
                raise ValueError(f'{path}:{number}: unknown status')
            pairs[key] = (proposal_scores(row['subscores'])
                          if row['status'] == 'completed' else None)
    return pairs


def matched_keys(runs):
    valid = [{k for k, value in run.items() if value is not None} for run in runs.values()]
    common = set.intersection(*valid) if valid else set()
    if not common:
        raise ValueError('no complete paper/harness pairs shared by all generators')
    return sorted(common)


def format_mean(values):
    mean = sum(values) / len(values)
    return str(mean.quantize(Decimal('0.001'), rounding=ROUND_HALF_UP))


def summary(runs):
    common = matched_keys(runs)
    for model, run in runs.items():
        groups = defaultdict(list)
        for harness, paper in common:
            scores = run[harness, paper]
            for group in [('generator', 'all'), ('harness', harness),
                          ('discipline', paper.split('/')[0])]:
                groups[group].append(scores)
        for (scope, name), values in groups.items():
            yield [model, scope, name, len(values), *map(format_mean, zip(*values))]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run', nargs=2, metavar=('MODEL', 'JSONL'), action='append', required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    try:
        runs = {}
        for model, path in args.run:
            if model in runs:
                raise ValueError('use distinct generator labels')
            runs[model] = read_run(Path(path))
        rows = list(summary(runs))
        args.output.parent.mkdir(parents=True, exist_ok=True)
        with args.output.open('x', newline='', encoding='utf-8-sig') as stream:
            writer = csv.writer(stream)
            writer.writerow(['generator', 'scope', 'group', 'matched_n', 'Overall', *DIMENSIONS])
            for row in rows:
                writer.writerow(["'" + v if isinstance(v, str) and v.lstrip().startswith(
                    ('=', '+', '-', '@')) else v for v in row])
    except (OSError, KeyError, ValueError, TypeError) as exc:
        parser.error(str(exc))
    print(f'{len(runs)} generators, {rows[0][3]} shared paper/harness pairs.')


if __name__ == '__main__':
    main()
