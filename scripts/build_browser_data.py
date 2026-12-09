"""Export browser data from database_release/frus_taiwan_1949_1951.sqlite into database_release/browser/data/*.json"""
import json, os, sqlite3, sys
from collections import defaultdict
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
con = sqlite3.connect(os.path.join(ROOT, 'database_release', 'frus_taiwan_1949_1951.sqlite')); con.row_factory = sqlite3.Row
OUT = os.path.join(ROOT, 'database_release', 'browser', 'data')
def dump(name, obj):
    with open(os.path.join(OUT, name), 'w', encoding='utf-8') as f: json.dump(obj, f, ensure_ascii=False, separators=(',', ':'))
codes = defaultdict(list)
for r in con.execute('select doc_id, theme, stance, quote, coding_method from stance_codes'): codes[r[0]].append([r[1], r[2], r[3], r[4]])
fn = defaultdict(list)
for r in con.execute('select doc_id, code, quote, function, note from mc_function'): fn[r[0]].append([r[1], r[2], r[3], r[4]])
hr = defaultdict(list)
for r in con.execute('select doc_id, passage, gemini_direction, reviewer_direction, reviewer_function from human_review'): hr[r[0]].append(list(r)[1:])
cmp_ = defaultdict(list)
for t, lab in [('indochina_codes', 'Indochina'), ('prc_codes', 'Beijing')]:
    for r in con.execute(f'select doc_id, theme, stance, quote from {t}'): cmp_[r[0]].append([lab, r[1], r[2], r[3]])
dfs = defaultdict(list)
for r in con.execute("select doc_id, assess, speaker, basis, quote from defensibility_codes where assess != 'N'"): dfs[r[0]].append(list(r)[1:])
docs = []
for r in con.execute('select * from documents order by date, doc_id'):
    i = r['doc_id']
    docs.append({'id': i, 'd': r['date'], 'v': r['volume'], 'h': r['heading'], 'a': r['agency_checked'] or r['agency_auto'], 'k': r['doc_kind'],
                 'tw': int(r['taiwan_mentions'] or 0), 's': r['taiwan_set'], 'st': r['ai_doc_stance'], 't': int(r['has_text']), 'w': int(r['words'] or 0),
                 'c': codes.get(i, []), 'f': fn.get(i, []), 'hr': hr.get(i, []), 'x': cmp_.get(i, []), 'df': dfs.get(i, [])})
dump('docs.json', docs)
by_vol = defaultdict(dict)
for r in con.execute('select doc_id, text from document_text'): by_vol[r[0].split('_')[0]][r[0]] = r[1]
for v, d in by_vol.items(): dump(f'text_{v}.json', d)
dump('events.json', [list(r) for r in con.execute('select date, event, doc_id from events order by date')])
dump('tables.json', [[t, con.execute(f'select count(*) from {t}').fetchone()[0]] for (t,) in con.execute("select name from sqlite_master where type='table'")])
for f in sorted(os.listdir(OUT)): print(f, os.path.getsize(os.path.join(OUT, f)) // 1024, 'KB')
