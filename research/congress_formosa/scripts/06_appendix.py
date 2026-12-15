"""Count Formosa/Taiwan in the Appendix (Extensions of Remarks) of the bound Congressional Record, vol 96.
Each Appendix item begins 'EXTENSION OF REMARKS / OF / HON. NAME / OF STATE / IN THE HOUSE.../SENATE... / <Weekday, Month D, 1950>'.
We split the text at each such header and record item date, chamber, member, party, whether it mentions Formosa/Taiwan.
Usage: python -I 06_appendix.py RAWDIR OUTDIR textfile1 [textfile2 ...]"""
import re, sys, os, csv, datetime, unicodedata
from collections import defaultdict
RAW, OUT = sys.argv[1:3]; FILES = sys.argv[3:]
TERM = re.compile(r"\b(F[o0]r(?:m|rn|nn|in)[o0]s(?:a|an|ans|e|ese)\b|Formosa\w*|T[a@]iw[a@]n\w*)", re.I)
HDR = re.compile(r"EXTENSIONS? OF REMARKS", re.I)
DATE = re.compile(r"(?:Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday)[,.]?\s+(January|February|March|April|May|June|July|August|September|October|November|December)\s+(\d{1,2})(?:\s*[<(][^>)]{0,60}[>)])?[,.]?\s*(19[45]\d)")
def norm(s): return re.sub(r'[^A-Z]', '', unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().upper())
STATES = {norm(n): a for a, n in [('AL','Alabama'),('AZ','Arizona'),('AR','Arkansas'),('CA','California'),('CO','Colorado'),('CT','Connecticut'),('DE','Delaware'),('FL','Florida'),('GA','Georgia'),('ID','Idaho'),('IL','Illinois'),('IN','Indiana'),('IA','Iowa'),('KS','Kansas'),('KY','Kentucky'),('LA','Louisiana'),('ME','Maine'),('MD','Maryland'),('MA','Massachusetts'),('MI','Michigan'),('MN','Minnesota'),('MS','Mississippi'),('MO','Missouri'),('MT','Montana'),('NE','Nebraska'),('NV','Nevada'),('NH','New Hampshire'),('NJ','New Jersey'),('NM','New Mexico'),('NY','New York'),('NC','North Carolina'),('ND','North Dakota'),('OH','Ohio'),('OK','Oklahoma'),('OR','Oregon'),('PA','Pennsylvania'),('RI','Rhode Island'),('SC','South Carolina'),('SD','South Dakota'),('TN','Tennessee'),('TX','Texas'),('UT','Utah'),('VT','Vermont'),('VA','Virginia'),('WA','Washington'),('WV','West Virginia'),('WI','Wisconsin'),('WY','Wyoming'),('AK','Alaska'),('HI','Hawaii'),('PR','Puerto Rico')]}
members = defaultdict(list)
for ch, fn in [('SENATE', 'S081_members.csv'), ('HOUSE', 'H081_members.csv')]:
    for r in csv.DictReader(open(os.path.join(RAW, 'voteview', fn), encoding='utf8')):
        if r['chamber'] in ('Senate', 'House'):
            members[(ch, norm(r['bioname'].split(',')[0]))].append((r['state_abbrev'], {'100': 'D', '200': 'R'}.get(r['party_code'], 'O'), r['bioname']))
def party(ch, name, state):
    toks = [t for t in re.split(r'\s+', name.strip()) if norm(t) not in ('JR', 'SR', 'II', 'III', '')]
    if not toks: return '', ''
    sur = norm(toks[-1]); st = STATES.get(norm(state or ''))
    c = members.get((ch, sur), [])
    if st: c = [x for x in c if x[0] == st] or c
    ps = {x[1] for x in c}
    if len(ps) == 1: return c[0][1], c[0][2]
    return ('?' if c else ''), ('ambiguous' if c else 'not matched')
items = []
lastdate = None
for fn in FILES:
    t = open(fn, encoding='utf8', errors='replace').read()
    pages = t.split('\f'); offs = [0]
    for p in pages: offs.append(offs[-1] + len(p) + 1)
    t = '\f'.join(pages)
    hs = [m.start() for m in HDR.finditer(t)]
    for i, s in enumerate(hs):
        e = hs[i + 1] if i + 1 < len(hs) else len(t)
        head = t[s:s + 600]
        dm = DATE.search(head)
        try: date = datetime.date(int(dm.group(3)), datetime.datetime.strptime(dm.group(1), '%B').month, int(dm.group(2))) if dm else None
        except ValueError: date = None
        if date and not (datetime.date(1950, 1, 3) <= date <= datetime.date(1951, 1, 2)): date = None  # quoted date, not the item date line
        dated = 'header' if date else 'carried'
        if date: lastdate = date
        else: date = lastdate
        nm = re.search(r"HON\.?\s+([^\n]+)", head); st = re.search(r"\n\s*O[FJ1][F']?'?\s+([A-Z][A-Za-z .]+?)(?:\s+IN THE|\s*\n)", head[nm.end():] if nm else '')
        ch = 'SENATE' if re.search(r'SENATE', head[:600]) and not re.search(r'HOUSE OF REP', head[:600]) else 'HOUSE'
        name = nm.group(1).strip() if nm else ''
        p, who = party(ch, name, st.group(1) if st else '')
        body = re.sub(r'-\s*\n\s*', '', t[s:e])
        hits = TERM.findall(body)
        page_idx = next(j for j in range(len(offs) - 1) if offs[j] <= s < offs[j + 1])
        first = body.find(hits[0]) if hits else -1
        items.append(dict(file=os.path.basename(fn), pdf_page=page_idx + 1, date=date or '', date_source=dated, chamber=ch, member=name, state=st.group(1).strip() if st else '',
                          party=p, member_match=who, hits=len(hits), title=re.sub(r'\s+', ' ', t[max(0, s - 120):s]).strip()[-100:],
                          snippet=re.sub(r'\s+', ' ', body[max(0, first - 300):first + 300]) if hits else ''))
os.makedirs(OUT, exist_ok=True)
with open(os.path.join(OUT, 'appendix_items.csv'), 'w', newline='', encoding='utf8') as f:
    w = csv.DictWriter(f, fieldnames=list(items[0].keys())); w.writeheader(); w.writerows(items)
print(len(items), 'items;', sum(1 for x in items if not x['date']), 'without date;', sum(1 for x in items if x['hits']), 'with Formosa/Taiwan')
