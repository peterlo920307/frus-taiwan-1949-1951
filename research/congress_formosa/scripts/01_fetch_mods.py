"""Fetch package MODS for bound Congressional Record vol 95 (1949) and 96 (1950) from GovInfo
(no API key needed) and build a granule table: granule id, title, class, page range, pdf url."""
import re, sys, time, csv, os, urllib.request, xml.etree.ElementTree as ET
RAW = sys.argv[1]; OUT = sys.argv[2]
os.makedirs(os.path.join(RAW, 'mods'), exist_ok=True)
UA = {'User-Agent': 'Mozilla/5.0 (academic research script)'}
NS = {'m': 'http://www.loc.gov/mods/v3', 'x': 'http://www.w3.org/1999/xlink'}
parts = [(1949, p) for p in range(1, 19)] + [(1950, p) for p in range(1, 21)]
rows = []
for yr, p in parts:
    pkg = f'GPO-CRECB-{yr}-pt{p}'
    fn = os.path.join(RAW, 'mods', pkg + '.xml')
    if not os.path.exists(fn):
        url = f'https://www.govinfo.gov/metadata/pkg/{pkg}/mods.xml'
        try:
            data = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120).read()
        except Exception as e:
            print('FAIL', pkg, e); continue
        open(fn, 'wb').write(data); time.sleep(0.5)
    root = ET.parse(fn).getroot()
    ptitle = root.find('m:titleInfo/m:title', NS)
    ptitle = ptitle.text if ptitle is not None else ''
    for ri in root.findall('m:relatedItem[@type="constituent"]', NS):
        gid = ri.get('ID', '')[3:]
        t = ri.find('m:titleInfo/m:title', NS); t = t.text if t is not None else ''
        ext = ri.find('m:extension', NS)
        cls = ''; first = last = ''
        if ext is not None:
            for f in ext.findall('m:field', NS):
                if f.get('name') == 'CRECBgranuleClass': cls = f.text
            pr = ext.find('m:printPageRange', NS)
            if pr is not None: first, last = pr.get('first'), pr.get('last')
        pdf = f'https://www.govinfo.gov/content/pkg/{pkg}/pdf/{gid}.pdf'
        rows.append(dict(year=yr, part=p, package=pkg, part_title=ptitle, granule=gid, title=t, cls=cls, first=first, last=last, pdf=pdf))
    print(pkg, ptitle, sum(1 for r in rows if r['package'] == pkg))
with open(OUT, 'w', newline='', encoding='utf8') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
