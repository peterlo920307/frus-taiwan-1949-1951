"""Aggregate mentions.csv + daily.csv into monthly / weekly / period tables.
Usage: python -I 05_aggregate.py OUTDIR"""
import csv, sys, os, datetime
from collections import defaultdict
OUT = sys.argv[1]
M = list(csv.DictReader(open(os.path.join(OUT, 'mentions.csv'), encoding='utf8')))
D = list(csv.DictReader(open(os.path.join(OUT, 'daily.csv'), encoding='utf8')))
def d(s): return datetime.date.fromisoformat(s)
def agg(keyf, label):
    rows = defaultdict(lambda: defaultdict(float))
    for r in D:
        k = keyf(d(r['date'])); c = r['chamber'][0]
        rows[k][c + '_days'] += 1
        rows[k][c + '_days_text'] += int(r['have_text'])
        rows[k][c + '_pages'] += int(r['mods_pages'])  # printed-page span of every sitting day (MODS), text or not
        if int(r['have_text']):
            rows[k][c + '_pages_hit'] += int(r['mention_pages'])
            rows[k][c + '_mentions'] += int(r['mentions']); rows[k][c + '_days_hit'] += int(r['mentions']) > 0
    turns = defaultdict(set); mem = defaultdict(set); memparty = defaultdict(set)
    for r in M:
        k = keyf(d(r['date'])); c = r['chamber'][0]
        turns[(k, c)].add(r['turn_id'])
        if r['party'] in ('R', 'D', 'O'):
            mem[(k, c)].add(r['member_match']); memparty[(k, c, r['party'])].add((r['member_match'], r['date']))
    out = []
    for k in sorted(rows):
        o = {label: k}
        for c, nm in (('S', 'senate'), ('H', 'house')):
            x = rows[k]
            o.update({f'{nm}_sitting_days': int(x[c + '_days']), f'{nm}_days_with_text': int(x[c + '_days_text']),
                      f'{nm}_pages': int(x[c + '_pages']), f'{nm}_pages_with_mention': int(x[c + '_pages_hit']),
                      f'{nm}_pages_with_mention_per100': round(100 * x[c + '_pages_hit'] / x[c + '_pages'], 2) if x[c + '_pages'] else '',
                      f'{nm}_days_with_mention': int(x[c + '_days_hit']), f'{nm}_mentions': int(x[c + '_mentions']),
                      f'{nm}_speaker_turns': len(turns[(k, c)]), f'{nm}_distinct_members': len(mem[(k, c)]),
                      f'{nm}_member_days_R': len(memparty[(k, c, 'R')]), f'{nm}_member_days_D': len(memparty[(k, c, 'D')])})
        out.append(o)
    return out
def write(name, rows):
    with open(os.path.join(OUT, name), 'w', newline='', encoding='utf8') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
write('monthly.csv', agg(lambda x: x.strftime('%Y-%m'), 'month'))
write('weekly.csv', agg(lambda x: (x - datetime.timedelta(days=x.weekday())).isoformat(), 'week_starting_monday'))
def period(x):
    P = [('1950-01-03', 'P1 Jan 3-Feb 14 1950 (Acheson statement debate; to Sino-Soviet treaty)'),
         ('1950-02-15', 'P2 Feb 15-May 17 1950 (treaty to Dulles memo)'),
         ('1950-05-18', 'P3 May 18-Jun 24 1950 (Dulles/Rusk planning to war)'),
         ('1950-06-25', 'P4 Jun 25-Jul 31 1950 (war, 7th Fleet)'), ('1950-08-01', 'P5 after Jul 1950')]
    if x < datetime.date(1950, 1, 3): return 'P0 1949 session'
    lab = None
    for s, l in P:
        if x >= datetime.date.fromisoformat(s): lab = l
    return lab
write('periods.csv', agg(period, 'period'))
print('ok')
