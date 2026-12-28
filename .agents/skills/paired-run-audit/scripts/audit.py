"""Compare two variants on matching task, seed and step budget. No network or writes."""
import argparse
import csv
import json
import sys
from collections import Counter, defaultdict


def audit(stream, first, second, count_errors=False):
    columns = ['variant', 'task', 'seed', 'budget', 'status']
    if not first.strip() or not second.strip() or first == second:
        raise ValueError('请指定两个不同的非空方案名')
    rows = csv.DictReader(stream)
    if sorted(rows.fieldnames or []) != sorted(columns):
        raise ValueError('表头需要且仅包含 ' + ', '.join(columns))
    data = {first: {}, second: {}}
    budgets = defaultdict(lambda: defaultdict(set))
    for n, row in enumerate(rows, 2):
        if None in row or not all((row[c] or '').strip() for c in columns):
            raise ValueError(f'第 {n} 行有缺失或多余字段')
        variant, task, seed, budget, status = (row[c].strip() for c in columns)
        if variant not in data:
            raise ValueError(f'第 {n} 行出现未指定的方案 {variant}')
        if not budget.isascii() or not budget.isdecimal():
            raise ValueError(f'第 {n} 行预算需要非负整数')
        if status not in ('success', 'failure', 'timeout', 'error'):
            raise ValueError(f'第 {n} 行状态无效')
        key = task, seed, int(budget)
        if key in data[variant]:
            raise ValueError(f'第 {n} 行重复记录 {variant} {key}')
        data[variant][key] = status
        budgets[task, seed][variant].add(key[2])
    a, b = data[first], data[second]
    if not a or not b:
        raise ValueError('两种方案都需要至少一条记录')
    counts = dict(both_success=0, first_only_success=0, second_only_success=0, both_failure=0)
    excluded, abnormal = [], []
    for key in sorted(a.keys() | b.keys()):
        x, y = a.get(key), b.get(key)
        pair = dict(task=key[0], seed=key[1], budget=key[2], first=x, second=y)
        has_error = any(s in ('error','timeout') for s in (x,y))
        if has_error:
            abnormal.append(pair)
        if x is None or y is None:
            excluded.append(dict(pair, reason='unmatched'))
        elif has_error and not count_errors:
            excluded.append(dict(pair, reason='unresolved'))
        else:
            outcome = { (True,True): 'both_success', (True,False): 'first_only_success',
                        (False,True): 'second_only_success', (False,False): 'both_failure'}
            counts[outcome[x == 'success', y == 'success']] += 1
    mismatches = [dict(task=k[0], seed=k[1], first=sorted(d[first]), second=sorted(d[second]))
                  for k,d in sorted(budgets.items()) if len(d)==2 and d[first]!=d[second]]
    total = sum(counts.values())
    wins_a = counts['both_success'] + counts['first_only_success']
    wins_b = counts['both_success'] + counts['second_only_success']
    def score(name, records, wins):
        return dict(name=name, raw=dict(Counter(records.values())), paired_success=wins,
                    paired_rate=wins/total if total else None)
    return dict(first=score(first,a,wins_a), second=score(second,b,wins_b),
                matched_keys=len(a.keys() & b.keys()), scored_pairs=total, outcomes=counts,
                second_minus_first_pp=100*(wins_b-wins_a)/total if total else None,
                count_errors_as_failures=count_errors, excluded=excluded,
                budget_mismatches=mismatches, abnormal_records=abnormal)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('csv_file')
    parser.add_argument('first')
    parser.add_argument('second')
    parser.add_argument('--count-errors-as-failures',action='store_true')
    args = parser.parse_args()
    try:
        with open(args.csv_file,encoding='utf-8-sig',newline='') as stream:
            print(json.dumps(audit(stream,args.first,args.second,args.count_errors_as_failures),
                             ensure_ascii=False,indent=2))
    except (OSError,ValueError,csv.Error) as error:
        sys.exit(str(error))
