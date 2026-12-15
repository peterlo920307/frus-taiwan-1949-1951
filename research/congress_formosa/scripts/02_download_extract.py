"""Download bound Congressional Record granule PDFs from GovInfo content links (no API key) with curl
(resume + stall detection), verify size against Content-Length, extract text with pdftotext
(reading-order mode; pages separated by form feed), then delete the PDF.
Usage: python -I 02_download_extract.py RAWDIR granules.csv LISTFILE(granule ids, in priority order) [workers]"""
import csv, os, sys, subprocess, time
from concurrent.futures import ThreadPoolExecutor
RAW, GCSV, LIST = sys.argv[1:4]
W = int(sys.argv[4]) if len(sys.argv) > 4 else 6
UA = 'Mozilla/5.0 (academic research script)'
tdir = os.path.join(RAW, 'text'); pdir = os.path.join(RAW, 'pdf_tmp')
os.makedirs(tdir, exist_ok=True); os.makedirs(pdir, exist_ok=True)
g = {r['granule']: r for r in csv.DictReader(open(GCSV, encoding='utf8'))}
ids = [l.strip() for l in open(LIST, encoding='utf8') if l.strip()]
log = open(os.path.join(RAW, 'download_log.txt'), 'a', encoding='utf8')
def clen(url):
    h = subprocess.run(['curl', '-s', '-I', '-L', '-A', UA, url], capture_output=True, text=True).stdout
    for line in h.splitlines():
        if line.lower().startswith('content-length:'): return int(line.split(':')[1])
    return None
def job(gid):
    out = os.path.join(tdir, gid + '.txt')
    if os.path.exists(out): return
    url = g[gid]['pdf']; pdf = os.path.join(pdir, gid + '.pdf')
    t0 = time.time()
    for attempt in range(12):
        try:
            n = clen(url)
            subprocess.run(['curl', '-s', '-L', '-A', UA, '-C', '-', '--speed-limit', '2000', '--speed-time', '45',
                            '--max-time', '900', '-o', pdf, url])
            have = os.path.getsize(pdf) if os.path.exists(pdf) else 0
            if n is None or have < n:
                log.write(f"PARTIAL\t{gid}\t{have}/{n}\t{attempt}\n"); log.flush(); time.sleep(5); continue
            subprocess.run(['pdftotext', pdf, out + '.tmp'], check=True)
            os.replace(out + '.tmp', out); os.remove(pdf)
            log.write(f"OK\t{gid}\t{have}\t{time.time()-t0:.0f}s\n"); log.flush(); return
        except Exception as e:
            log.write(f"ERR\t{gid}\t{attempt}\t{e}\n"); log.flush()
            if os.path.exists(pdf) and attempt % 3 == 2: os.remove(pdf)
            time.sleep(10)
    log.write(f"FAIL\t{gid}\n"); log.flush()
with ThreadPoolExecutor(W) as ex: list(ex.map(job, ids))
log.write('DONE batch\n'); log.flush()
