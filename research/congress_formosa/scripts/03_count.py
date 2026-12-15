"""Count Formosa/Taiwan mentions in bound Congressional Record proceedings text (vol 95-96).
Outputs: mentions.csv (one row per mention with date, chamber, printed page, attributed speaker, party, snippet),
pages.csv (page-level), daily.csv (all sitting days with page counts).
Usage: python -I 03_count.py RAWDIR granules.csv OUTDIR"""
import csv, os, re, sys, datetime, unicodedata
from collections import defaultdict
RAW, GCSV, OUT = sys.argv[1:4]
TERM = re.compile(r"\b(F[o0]r(?:m|rn|nn|in)[o0]s(?:a|an|ans|e|ese)\b|Formosa\w*|T[a@]iw[a@]n\w*)", re.I)
SPK = re.compile(r"(?:(?:^|\n)\s*(?:[^\w\n]{0,3}\s*)?|(?<=[.?!:\"'’)]\s))(Mr\.|Mrs\.|Miss|The)\s+([A-Z][A-Za-z'’\-]+(?:\s+[A-Z][A-Za-z'’\-]+)?(?:\s+of\s+[A-Z][a-z]+(?:\s+[A-Z][a-z]+)?)?)\s*[.,]\s")
# --- members (Voteview, 81st Congress) ---
def norm(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().upper()
    return re.sub(r'[^A-Z]', '', s)
STATES = {}
for ab, nm in [('AL','Alabama'),('AZ','Arizona'),('AR','Arkansas'),('CA','California'),('CO','Colorado'),('CT','Connecticut'),('DE','Delaware'),('FL','Florida'),('GA','Georgia'),('ID','Idaho'),('IL','Illinois'),('IN','Indiana'),('IA','Iowa'),('KS','Kansas'),('KY','Kentucky'),('LA','Louisiana'),('ME','Maine'),('MD','Maryland'),('MA','Massachusetts'),('MI','Michigan'),('MN','Minnesota'),('MS','Mississippi'),('MO','Missouri'),('MT','Montana'),('NE','Nebraska'),('NV','Nevada'),('NH','New Hampshire'),('NJ','New Jersey'),('NM','New Mexico'),('NY','New York'),('NC','North Carolina'),('ND','North Dakota'),('OH','Ohio'),('OK','Oklahoma'),('OR','Oregon'),('PA','Pennsylvania'),('RI','Rhode Island'),('SC','South Carolina'),('SD','South Dakota'),('TN','Tennessee'),('TX','Texas'),('UT','Utah'),('VT','Vermont'),('VA','Virginia'),('WA','Washington'),('WV','West Virginia'),('WI','Wisconsin'),('WY','Wyoming')]:
    STATES[norm(nm)] = ab
members = defaultdict(list)  # (chamber, surname) -> [(state, party, bioname)]
for ch, fn in [('SENATE', 'S081_members.csv'), ('HOUSE', 'H081_members.csv')]:
    for r in csv.DictReader(open(os.path.join(RAW, 'voteview', fn), encoding='utf8')):
        if r['chamber'] not in ('Senate', 'House'): continue
        sur = norm(r['bioname'].split(',')[0])
        party = {'100': 'D', '200': 'R'}.get(r['party_code'], 'O')
        members[(ch, sur)].append((r['state_abbrev'], party, r['bioname']))
def party_of(ch, name):
    if name is None: return '', ''
    m = re.match(r"(.+?)\s+of\s+(.+)$", name)
    sur, st = (m.group(1), STATES.get(norm(m.group(2)))) if m else (name, None)
    cands = members.get((ch, norm(sur)), [])
    if not cands and sur.isupper() is False and sum(1 for c in sur if c.isupper()) >= 3 or (not cands and sur.upper() == sur):
        # OCR-damaged all-caps surname (e.g. 'EMITH', 'LUCAft'): closest 81st-Congress surname in that chamber, cutoff 0.8
        import difflib
        pool = [k[1] for k in members if k[0] == ch]
        cm = difflib.get_close_matches(norm(sur), pool, n=1, cutoff=0.8)
        if cm: cands = members[(ch, cm[0])]
    if st: cands = [c for c in cands if c[0] == st]
    parties = {c[1] for c in cands}
    if len(parties) == 1: return cands[0][1], cands[0][2] + ('' if len(cands) == 1 else ' (ambiguous person, same party)')
    return ('?', 'ambiguous') if cands else ('', 'not matched')
NONMEMBER = {'PRESIDING','VICE','SPEAKER','CHAIRMAN','CHAPLAIN','CLERK','SPEAKERPRO','LEGISLATIVE'}
import bisect
def tags_of(text):
    out = []
    for m in SPK.finditer(text):
        title, nm = m.group(1), m.group(2)
        if title == 'The' and sum(1 for c in nm if c.isupper()) < 4: continue
        if title == 'The': out.append((m.start(), 'CHAIR/OTHER: ' + nm, None)); continue
        if sum(1 for c in nm.split(' of ')[0] if c.isupper()) < 2: continue
        out.append((m.start(), nm, nm))
    return out
def speaker_at(tags, starts, pos):
    i = bisect.bisect_right(starts, pos) - 1
    if i < 0: return None, None, -1
    return tags[i][1], tags[i][2], tags[i][0]
g = list(csv.DictReader(open(GCSV, encoding='utf8')))
os.makedirs(OUT, exist_ok=True)
mentions, pages_out, daily = [], [], []
for r in g:
    if r['cls'] not in ('SENATE', 'HOUSE'): continue
    fn = os.path.join(RAW, 'text', r['granule'] + '.txt')
    date = datetime.datetime.strptime(r['title'].split(': ', 1)[1], '%B %d, %Y').date()
    if not os.path.exists(fn):
        daily.append(dict(date=date, chamber=r['cls'], granule=r['granule'], have_text=0, mods_pages=int(r['last']) - int(r['first']) + 1, pdf_pages=0, mention_pages=0, mentions=0)); continue
    raw = open(fn, encoding='utf8', errors='replace').read()
    pgs = raw.split('\f')
    if pgs and not pgs[-1].strip(): pgs = pgs[:-1]
    # carry the last speaker across pages: build a joined text with offsets
    joined = ''; offs = []
    for p in pgs:
        p = re.sub(r'-\s*\n\s*', '', p)  # de-hyphenate line breaks
        offs.append(len(joined)); joined += p + '\n'
    offs.append(len(joined))
    tags = tags_of(joined); starts = [t[0] for t in tags]
    npm = nm_ = 0
    for i in range(len(pgs)):
        seg = joined[offs[i]:offs[i + 1]]
        hits = list(TERM.finditer(seg))
        printed = int(r['first']) + i
        if hits:
            npm += 1; nm_ += len(hits)
        for h in hits:
            pos = offs[i] + h.start()
            spk, nm, toff = speaker_at(tags, starts, pos)
            party, who = party_of(r['cls'], nm) if nm else ('', '')
            snip = re.sub(r'\s+', ' ', joined[max(0, pos - 250):pos + 250])
            mentions.append(dict(date=date, chamber=r['cls'], granule=r['granule'], pdf_page=i + 1, printed_page_approx=printed,
                                 term=h.group(0), turn_id=f"{r['granule']}@{toff}", speaker=spk or '', party=party, member_match=who, snippet=snip))
        pages_out.append(dict(date=date, chamber=r['cls'], granule=r['granule'], pdf_page=i + 1, printed_page_approx=printed, hits=len(hits)))
    daily.append(dict(date=date, chamber=r['cls'], granule=r['granule'], have_text=1, mods_pages=int(r['last']) - int(r['first']) + 1, pdf_pages=len(pgs), mention_pages=npm, mentions=nm_))
for name, rows in [('mentions.csv', mentions), ('pages.csv', pages_out), ('daily.csv', daily)]:
    with open(os.path.join(OUT, name), 'w', newline='', encoding='utf8') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
print(len(mentions), 'mentions;', sum(d['have_text'] for d in daily), 'of', len(daily), 'granules with text')
