"""Write data/readings.csv and data/readings.jsonl: every undecided numeral that a total or the context settles."""
import csv, json
from evaluate import *

NAME = {'C': 'grain_capacity', 'X': 'count'}

def main():
    train = [(t, e) for t in T for e in t['entries'] if e['gold']]
    targets = [(t, e) for t in T for e in t['entries'] if e['amb'] or e['amb2']]
    scores = run(train, targets)
    totals = {}
    for tid, r, members, s, _ in balances(T):
        for e in members + [r]:
            if e['amb'] or e['amb2']:
                totals.setdefault((tid, e['i']), set()).add(s)
    rows = []; tally = Counter(targets=len(targets))
    for v, (t, e) in zip(scores, targets):
        a = totals.get((t['id'], e['i'])); a = next(iter(a)) if a and len(a) == 1 else None
        l = lab(v)
        if not (a or l): tally['undecided'] += 1; continue
        if a and l and a != l: tally['conflict'] += 1; continue
        k = a or l; conf = 'confirmed_by_total' if a else 'estimated'; tally[conf] += 1; tally[NAME[k]] += 1
        values = sorted({x for s, x in e['r2'].items() if (s in SIX) == (k == 'C')})
        assert len(values) == 1
        rows.append(dict(cdli_id=t['id'], period='Uruk ' + t['per'].upper(), surface=e['surface'], column=e['col'], line=e['line'],
                         numeral_damaged=e['hash'], system=NAME[k], n14_value=6 if k == 'C' else 10, value_in_n01=str(values[0]),
                         confidence=conf, basis='total+context' if a and l else 'total' if a else 'context', capacity_score=round(float(v), 3)))
    with open(os.path.join(ROOT, 'data', 'readings.csv'), 'w', newline='') as f:
        w = csv.DictWriter(f, rows[0]); w.writeheader(); w.writerows(rows)
    with open(os.path.join(ROOT, 'data', 'readings.jsonl'), 'w') as f:
        for r in rows: f.write(json.dumps(r, ensure_ascii=False) + '\n')
    print(dict(tally))

if __name__ == '__main__':
    main()
