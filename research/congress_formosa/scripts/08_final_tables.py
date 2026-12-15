"""Merge proceedings (data/monthly.csv, periods.csv) and Appendix (data/appendix_items.csv) into final CSVs.
Usage: python -I 08_final_tables.py DATADIR OUTCSV"""
import csv, sys, os, datetime
from collections import Counter, defaultdict
DD, OUT = sys.argv[1:3]
mon = {r['month']: r for r in csv.DictReader(open(os.path.join(DD, 'monthly.csv'), encoding='utf8'))}
app = list(csv.DictReader(open(os.path.join(DD, 'appendix_items.csv'), encoding='utf8')))
at, ah, ap = Counter(), Counter(), Counter()
for x in app:
    m = x['date'][:7]; at[m] += 1
    if int(x['hits']): ah[m] += 1; ap[(m, x['party'])] += 1
SESSION = {'1949-11': 'recess (adjourned sine die Oct 19, 1949)', '1949-12': 'recess', '1950-10': 'recess (Sept 23-Nov 27, 1950)',
           '1950-11': 'returned Nov 27 (lame-duck session)'}
cols = ['month', 'in_session_note',
        'senate_sitting_days', 'senate_pages', 'senate_days_with_mention', 'senate_pages_with_mention', 'senate_pages_with_mention_per100', 'senate_mentions', 'senate_speaker_turns', 'senate_distinct_members', 'senate_member_days_R', 'senate_member_days_D',
        'house_sitting_days', 'house_pages', 'house_days_with_mention', 'house_pages_with_mention', 'house_pages_with_mention_per100', 'house_mentions', 'house_speaker_turns', 'house_distinct_members', 'house_member_days_R', 'house_member_days_D',
        'appendix_items_total', 'appendix_items_with_mention', 'appendix_items_with_mention_R', 'appendix_items_with_mention_D', 'appendix_coverage']
rows = []
for y in (1949, 1950):
    for mm in range(1, 13):
        m = f'{y}-{mm:02d}'; r = mon.get(m, {})
        o = {c: r.get(c, 0) for c in cols}
        o['month'] = m; o['in_session_note'] = SESSION.get(m, 'in session')
        for c in ('senate_pages_with_mention_per100', 'house_pages_with_mention_per100'):
            o[c] = r.get(c, '')
        cov = '1950-01' <= m <= '1950-07'
        o['appendix_items_total'] = at[m] if cov else ''
        o['appendix_items_with_mention'] = ah[m] if cov else ''
        o['appendix_items_with_mention_R'] = ap[(m, 'R')] if cov else ''
        o['appendix_items_with_mention_D'] = ap[(m, 'D')] if cov else ''
        o['appendix_coverage'] = 'parsed (Appendix parts 13-16)' if cov else 'not parsed'
        rows.append(o)
with open(OUT, 'w', newline='', encoding='utf8') as f:
    w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(rows)
# appendix by period
def per(d):
    d = datetime.date.fromisoformat(d)
    for s, l in [('1950-08-01', 'P5'), ('1950-06-25', 'P4'), ('1950-05-18', 'P3'), ('1950-02-15', 'P2'), ('1950-01-03', 'P1')]:
        if d >= datetime.date.fromisoformat(s): return l
    return 'P0'
pt, ph = Counter(), Counter()
for x in app:
    p = per(x['date']); pt[p] += 1; ph[p] += int(x['hits']) > 0
for p in sorted(pt): print('appendix', p, pt[p], ph[p], round(100 * ph[p] / pt[p], 2))
