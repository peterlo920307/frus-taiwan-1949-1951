"""Print verbatim context for a phrase in a granule text, with the printed page number read from the page's running head.
Usage: python -I 07_examples.py RAWDIR GRANULE 'phrase' [chars]"""
import sys, re, os
sys.stdout.reconfigure(encoding="utf-8")
RAW, G, PH = sys.argv[1:4]; N = int(sys.argv[4]) if len(sys.argv) > 4 else 700
t = open(os.path.join(RAW, 'text', G + '.txt'), encoding='utf8', errors='replace').read()
pages = t.split('\f')
for i, p in enumerate(pages):
    q = re.sub(r'\s+', ' ', re.sub(r'-\s*\n\s*', '', p))
    k = q.find(PH)
    if k >= 0:
        heads = re.findall(r'CONGRESSIONAL RECORD[^\n]{0,20}?(\d{3,5})|(\d{3,5})\s*\n?\s*CONGRESSIONAL RECORD', p)
        print('pdf page', i + 1, 'running-head numbers:', heads[:3])
        print(re.sub(r'\s+', ' ', q[max(0, k - N // 2):k + N // 2]))
        print('======')
