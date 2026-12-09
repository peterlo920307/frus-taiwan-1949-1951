"""Build the project database: database_release/frus_taiwan_1949_1951.sqlite plus one CSV per table and DATA_DICTIONARY.md.
Reads only files already in the project (no API calls). Usage: python -I scripts/build_database.py"""
import csv, glob, json, os, re, sqlite3, sys
sys.stdout.reconfigure(encoding='utf-8')
csv.field_size_limit(10**8)
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, 'database_release'); os.makedirs(os.path.join(OUT, 'csv'), exist_ok=True)
P = lambda *a: os.path.join(ROOT, *a)
def rd(path): return list(csv.DictReader(open(P(path), encoding='utf-8-sig')))
def quotes(s):
    """'theme:X = quote || theme:Y = quote' -> [(theme, X, quote)]"""
    out = []
    for part in (s or '').split(' || '):
        m = re.match(r'\s*(\w+):(\w+)\s*=\s*(.*)', part, re.S)
        if m: out.append((m.group(1), m.group(2), m.group(3).strip()))
    return out
T = {}   # table -> (columns, rows, description, column notes)

# documents
docs = rd('release/frus_docs_1949_1951.csv')
core = {r['doc_id']: r for r in rd('release/frus_core_coded_1949_1951.csv')}
peri = {r['doc_id']: r for r in rd('release/frus_periph_coded_single_pass.csv')}
texts = {os.path.basename(f)[:-4]: f for f in glob.glob(P('database', 'doc_text', '*.txt'))}
cols = list(docs[0].keys()) + ['taiwan_set', 'ai_doc_stance', 'agency_checked', 'has_text']
rows = []
for d in docs:
    i = d['doc_id']; s = 'core' if i in core else 'periph' if i in peri else ''
    rows.append([d[c] for c in docs[0]] + [s, core[i]['stance'] if i in core else peri[i]['ai_doc_stance'] if i in peri else '',
                 core[i]['agency'] if i in core else '', 1 if i in texts else 0])
T['documents'] = (cols, rows, 'Every dated document in the 8 core FRUS volumes for 1949-1951 (TEI XML, Office of the Historian).', {
    'doc_id': 'FRUS id: volume + document number, e.g. frus1950v06_d177', 'date': 'earliest possible date (ISO)', 'date_max': 'latest possible date',
    'period': 'p1_before_treaty (to Feb 13, 1950) / p2_treaty_to_war (Feb 14-Jun 24, 1950) / p3_after_war (from Jun 25, 1950)',
    'doc_kind': 'automatic: message, memorandum, editorial_note ...', 'agency_auto': 'author agency guessed from the heading',
    'taiwan_mentions': 'count of Formosa/Taiwan in the text (editorial notes excluded)', 'taiwan_set': 'core = 5+ mentions, coded twice; periph = 1-4 mentions, coded once',
    'ai_doc_stance': 'document stance from the AI codes: P protect, D disengage, mixed, none', 'agency_checked': 'agency checked by hand (core only)',
    'has_text': '1 if the full text is in document_text'})

# document_text
T['document_text'] = (['doc_id', 'text'], [[i, re.sub(r'[ \t]+', ' ', open(f, encoding='utf-8').read()).strip()] for i, f in sorted(texts.items())],
    'Full text (footnotes removed) of every document that mentions Formosa/Taiwan, and a few others read for the project.', {'text': 'plain text from the TEI XML'})

# stance_codes
rows = []
for i, r in core.items():
    for part in re.split(r'\s*\|\|\s*|\s*(?=\[\w+:\w+\])', r['evidence_quotes'] or ''):
        m = re.match(r'\[(\w+):(\w+)\]\s*(.*)', part.strip(), re.S)
        if m: rows.append(['core', i, r['date'], r['period'], m.group(1), m.group(2), m.group(3).strip(), r['coding_method']])
for r in rd('release/frus_periph_segments_single_pass.csv'):
    rows.append(['periph', r['doc_id'], r['date'], r['period'], r['dimension'], r['polarity'], r['quote'], 'single_pass'])
T['stance_codes'] = (['taiwan_set', 'doc_id', 'date', 'period', 'theme', 'stance', 'quote', 'coding_method'], rows,
    'AI codes (TACIT + Google Gemini) of US stance on Taiwan, one row per theme and stance found in a document, with the verbatim quote.', {
    'theme': 'strategic_value, military_commitment, political_support, korea_link, international_solution', 'stance': 'P protect / D disengage',
    'quote': 'verbatim evidence, checked against the text', 'coding_method': 'agreed (two passes agree), adjudicated (third pass decided), single_pass (peripheral)'})

# mc_function
rows = [['core', r['doc_id'], r['date'], r['period'], r['author'], r['agency'], r['code'], r['quote'], r['function'], r['note'], r['lite'], r['gemma'], r['flash']]
        for r in rd('release/military_commitment_function_coding.csv')]
pk = {r['item']: r for r in rd('function_coding/periph/key.csv')}
for f in sorted(glob.glob(P('function_coding', 'periph', 'out_b*.csv'))):
    for r in csv.DictReader(open(f, encoding='utf-8-sig')):
        k = pk.get(r['item'])
        if k: rows.append(['periph', k['doc_id'], k['date'], k['period'], '', '', k['code'], '', r['label'], r['reason'], '', '', ''])
T['mc_function'] = (['taiwan_set', 'doc_id', 'date', 'period', 'author', 'agency', 'code', 'quote', 'function', 'note', 'check_gemini_lite', 'check_gemma', 'check_gemini_flash'], rows,
    'Each military-commitment code classed by Claude: A argument on an open question, R restatement/report/execution of adopted policy, E assessment, X miscoded.', {
    'code': 'P for / D against a US military commitment', 'function': 'Claude label', 'check_*': 'blind second AI coders (core only; flash stopped after 44)'})

# argument_check
a = rd('release/argument_scope_check.csv')
T['argument_check'] = (list(a[0].keys()), [list(r.values()) for r in a],
    'Strict re-check of all 137 argument codes: about Taiwan, by a US executive official, an argument (scope T/N); direction OK/WRONG.', {'scope': 'T passes, N fails', 'code_used': 'direction after correction'})

# model_checks (Claude blind recode of all 253 core documents)
rows = []
for r in rd('validation/claude_full_253.csv'):
    q = {(t, s): x for t, s, x in quotes(r['quotes'])}
    for th in ['strategic_value', 'military_commitment', 'political_support', 'korea_link', 'international_solution']:
        for s in 'PD':
            if r[f'{th}_{s}'] == '1': rows.append(['claude-sonnet (blind, dates masked)', r['doc_id'], th, s, q.get((th, s), ''), r['stance']])
T['model_checks'] = (['coder', 'doc_id', 'theme', 'stance', 'quote', 'coder_doc_stance'], rows,
    'Blind re-code of the 253 core documents by Claude, for comparison with stance_codes. Other model checks (gemma, Gemini 3.8 flash, 50 documents) are in release/cross_model_pairs.csv.', {})

# human_review
hk = {r['no']: r for r in rd('validation/human/key.csv')}; ha = {r['no']: r for r in rd('validation/human/answers.csv')}
hi = {str(x['no']): x for x in json.load(open(P('validation', 'human', 'items.json'), encoding='utf-8'))}
T['human_review'] = (['item', 'doc_id', 'period', 'sample_role', 'passage', 'gemini_direction', 'claude_direction_doc', 'reviewer_direction', 'claude_function', 'gemini_lite_function', 'reviewer_function', 'reviewer_unsure'],
    [[n, hk[n]['doc_id'], hk[n]['period'], hk[n]['src'], hi[n]['target'], hk[n]['gemini_dir'], hk[n]['claude_dir'], ha[n]['dir'], hk[n]['claude_fn'], hk[n]['gemini_fn'], ha[n]['fn'], ha[n]['unsure']] for n in sorted(hk, key=int)],
    'One human reviewer judged 40 passages (36 stratified military-commitment codes, 4 controls) with dates masked; the model codes were visible, so this is a review, not blind coding.', {
    'sample_role': 'code = a coded passage; control = a passage without a military-commitment code', 'reviewer_direction': 'P / D / N (not a US stance on military means)', 'reviewer_function': 'A argument / R restatement / E assessment (blank when N)'})

def coded(folder, prefix, stances, label, desc):
    key = {r['packet_id']: r for r in rd(f'validation/{folder}/key.csv')}
    rows = []
    for f in sorted(glob.glob(P('validation', folder, f'out_s1_b*.csv'))):
        for r in csv.DictReader(open(f, encoding='utf-8-sig')):
            k = key.get(r['packet_id'])
            if not k: continue
            q = {(t, s): x for t, s, x in quotes(r.get('quotes', ''))}
            for c in r:
                m = re.match(r'(\w+)_([%s])$' % stances, c)
                if m and r[c] == '1': rows.append([k['doc_id'], k['date'], m.group(1), m.group(2), q.get((m.group(1), m.group(2)), '')])
    T[label] = (['doc_id', 'date', 'theme', 'stance', 'quote'], rows, desc, {})
coded('indochina', 'i', 'PD', 'indochina_codes', 'Comparison case: all 354 US documents naming Indochina 3+ times (1949-1951), coded by Claude: P commit / D hold back, by theme.')
coded('prc', 'c', 'AC', 'prc_codes', 'US attitude to the Chinese Communist regime: 300 US-authored documents (25 per quarter), coded by Claude: A accommodate / C confront, by theme.')

# defensibility_codes
dk = {r['id']: r for r in rd('validation/defensibility/key.csv')}
di = {x['id']: x for x in json.load(open(P('validation', 'defensibility', 'candidates.json'), encoding='utf-8'))}
rows = []
for f in sorted(glob.glob(P('validation', 'defensibility', 'out_s1_b*.csv'))):
    for r in csv.DictReader(open(f, encoding='utf-8-sig')):
        k = dk[r['id']]; rows.append([r['id'], k['doc_id'], k['date'], k['agency'], di[r['id']]['target'], r['assess'], r['speaker'], r['basis'], r['quote']])
T['defensibility_codes'] = (['id', 'doc_id', 'date', 'agency', 'sentence', 'assess', 'speaker', 'basis', 'quote'], sorted(rows, key=lambda x: x[2]),
    'Every sentence (Jan 1949-Dec 1950) that names Taiwan and an assessment word, coded by Claude: will Taiwan stay out of Communist control without new US military action?', {
    'assess': 'F falls / H holds / U uncertain / N no assessment', 'speaker': 'US official or OTHER', 'basis': 'MIL, POL, EXT, MIXED, NONE', 'sentence': 'dates masked as coded'})

# aid
a = rd('release/aid_taiwan_korea_fy1946_1960.csv')
T['aid'] = (list(a[0].keys()), [list(r.values()) for r in a], 'US aid obligations to Taiwan and South Korea, FY1946-1960, million constant 2020 USD (USAID Greenbook, prepared Aug 9, 2022).', {})

# events
EV = [('1949-03-01', 'NSC 37/5: deny Formosa by diplomatic and economic means, no fleet', 'frus1949v09_d320'),
      ('1949-10-06', 'NSC 37/8: JCS view that Formosa does not justify overt military action', 'frus1949v09_d431'),
      ('1949-12-27', 'NSC 37/9 circulated: JCS recommend a modest military aid programme', 'frus1949v09_d488'),
      ('1949-12-29', 'Acheson meets the Joint Chiefs on Formosa', 'frus1949v09_d490'),
      ('1949-12-30', 'NSC 48/2 on Asia policy', 'frus1949v07p2_d387'),
      ('1950-01-05', 'Truman statement: no military aid or advice to forces on Formosa; Acheson meets Knowland and Smith', 'frus1950v06_d127'),
      ('1950-02-14', 'Sino-Soviet Treaty of Friendship signed', ''),
      ('1950-03-07', 'Acheson to Johnson: no export licences for tanks and aircraft for Formosa', 'frus1950v06_d161'),
      ('1950-03-09', 'Acheson recommends immediate military assistance for Indochina', 'frus1950v06_d20'),
      ('1950-04-14', 'Acheson to Johnson: no further supply from US stores', 'frus1950v06_d166'),
      ('1950-04-17', 'Rusk to Acheson on the CIA reappraisal: fall of Taiwan in 1950 still most likely', 'frus1950v06_d169'),
      ('1950-04-24', 'Admiral Sherman: Formosa could probably be written off within six months', 'frus1950v06_d708'),
      ('1950-04-28', 'State tells France it agrees in principle to military aid for Indochina', 'frus1950v06_d505'),
      ('1950-05-01', 'Truman approves military aid for Indochina', 'frus1950v06_d507'),
      ('1950-05-17', 'Strong from Taipei after the Chusan evacuation: "fate of Taiwan sealed"', 'frus1950v06_d177'),
      ('1950-05-18', 'Dulles memorandum: take a stand on Formosa', 'frus1950v01_d94'),
      ('1950-05-30', 'Rusk draft: neutralize Formosa', 'frus1950v06_d183'),
      ('1950-05-31', 'Howe memorandum on the neutralization plan', 'frus1950v06_d182'),
      ('1950-06-22', "Dulles relays MacArthur's June 14 memorandum on Formosa", 'frus1950v06_d194'),
      ('1950-06-25', 'Korean War begins; at Blair House Acheson proposes the Seventh Fleet', 'frus1950v07_d86'),
      ('1950-06-27', 'Truman statement: Seventh Fleet to prevent attack on Formosa and operations from it', ''),
      ('1950-07-31', 'Acheson to Johnson: preventive bombing of the mainland unacceptable', 'frus1950v06_d231'),
      ('1950-11-11', 'Acheson to Marshall: neutralization of Formosa pending a settlement', 'frus1950v06_d342'),
      ('1950-12-05', 'Truman-Attlee talks: only naval and air force could keep the Communists out of Formosa', 'frus1950v07_d977'),
      ('1951-12-07', 'Acheson to Lovett: strengthen the defensive capabilities of Formosa', 'frus1951v07p2_d235')]
T['events'] = (['date', 'event', 'doc_id'], [list(e) for e in EV], 'Key dated events used in the analysis, with the FRUS document that records them (blank: public event).', {})

# codebooks
cb = [('taiwan_stance', 'release/codebook.md'), ('indochina', 'validation/indochina/codebook_indochina.md'), ('prc', 'validation/prc/codebook_prc.md'),
      ('defensibility', 'validation/defensibility/CODEBOOK.md')]
T['codebooks'] = (['name', 'source_file', 'text'], [[n, f, open(P(f), encoding='utf-8').read()] for n, f in cb if os.path.exists(P(f))], 'The coding rules given to the AI coders.', {})

# write
db = os.path.join(OUT, 'frus_taiwan_1949_1951.sqlite')
if os.path.exists(db): os.remove(db)
con = sqlite3.connect(db)
for t, (cols, rows, desc, notes) in T.items():
    con.execute(f'CREATE TABLE {t} ({", ".join(f"[{c}] TEXT" for c in cols)})')
    con.executemany(f'INSERT INTO {t} VALUES ({",".join("?" * len(cols))})', rows)
    with open(os.path.join(OUT, 'csv', f'{t}.csv'), 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f); w.writerow(cols); w.writerows(rows)
for ix in ['documents(doc_id)', 'document_text(doc_id)', 'stance_codes(doc_id)', 'mc_function(doc_id)']:
    con.execute(f'CREATE INDEX ix_{ix.split("(")[0]} ON {ix}')
con.commit()
L = ['# Data dictionary: FRUS Taiwan database, 1949-1951', '', 'File: frus_taiwan_1949_1951.sqlite (SQLite; all columns stored as text). The same tables are in csv/.',
     'Built by scripts/build_database.py from the project files. AI coding: Google Gemini (production) and Claude (checks and comparison studies); one human reviewer for 40 passages.', '']
for t, (cols, rows, desc, notes) in T.items():
    L += [f'## {t} ({len(rows):,} rows)', '', desc, '', '| column | meaning |', '|:--|:--|'] + [f'| {c} | {notes.get(c, "")} |' for c in cols] + ['']
open(os.path.join(OUT, 'DATA_DICTIONARY.md'), 'w', encoding='utf-8').write('\n'.join(L))
for t, (cols, rows, *_ ) in T.items(): print(f'{t:22s} {len(rows):>7,}')
print(os.path.getsize(db) // 1024, 'KB')
