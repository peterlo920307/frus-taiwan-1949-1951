"""Monthly table of day-chamber granules returned by GovInfo full-text search
(query: collection:CRECB AND (Formosa OR Formosan OR Taiwan), run once, saved in raw/search/formosa_taiwan.json)
vs. all sitting day-chamber granules. Usage: python -I 04_search_granules.py raw/search/formosa_taiwan.json granules.csv out.csv"""
import json, csv, sys, datetime
from collections import Counter
S, G, OUT = sys.argv[1:4]
hits = {x['granuleId'] for x in json.load(open(S, encoding='utf8'))['results']}
tot, hit = Counter(), Counter()
for r in csv.DictReader(open(G, encoding='utf8')):
    if r['cls'] not in ('SENATE', 'HOUSE'): continue
    m = datetime.datetime.strptime(r['title'].split(': ', 1)[1], '%B %d, %Y').strftime('%Y-%m')
    tot[(m, r['cls'])] += 1; hit[(m, r['cls'])] += r['granule'] in hits
months = [f'{y}-{m:02d}' for y in (1949, 1950) for m in range(1, 13)] + ['1951-01']
with open(OUT, 'w', newline='', encoding='utf8') as f:
    w = csv.writer(f); w.writerow(['month', 'senate_sitting_days', 'senate_days_with_hit', 'house_sitting_days', 'house_days_with_hit'])
    for m in months:
        w.writerow([m, tot[(m, 'SENATE')], hit[(m, 'SENATE')], tot[(m, 'HOUSE')], hit[(m, 'HOUSE')]])
        print(m, tot[(m, 'SENATE')], hit[(m, 'SENATE')], tot[(m, 'HOUSE')], hit[(m, 'HOUSE')])
