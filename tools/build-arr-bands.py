#!/usr/bin/env python3
"""Write the Good (Band 4) and Excellent (Band 5) articles, reviews and reports into their samples files.

11 Dec 2026 (the owner: "please", after "have all the changes in the samples, pass good excellent been applied to
other task types"). Pass is each text's Guided answer, unchanged and kept clean. Good and Excellent are written by
hand in tools/article-bands.py, tools/review-bands.py and tools/report-bands.py; this script checks each one and
lands nothing if any check fails (unless --force):
  - every marked phrase is on the task's model cards (a piece between the card's "…", its "/" choices read as
    choices, [Name] as the thing reviewed): articles article-cards-models.json; reviews reviews-cards-models.json
    (the shared pools, the hinges and closing lines of every type, and the review's own type's aims, keys and
    verdicts); reports reports-cards-models.json (the shared pools, every type's closing lines, the report's own
    type's hinges, aims and keys);
  - as many paragraphs as the Pass answer, 140 to 190 words (a report's headings not counted), no invented evidence.
Articles and reviews land as good / excellent blocks beside guided (label + sentences, the card phrases in «»);
reports as styles.good / styles.excellent HTML under the Pass answer's own headings. Then run
tools/build-samples-gallery.py. Never edit these keys by hand.
"""
import importlib.util, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W = os.path.join(ROOT, 'skills', 'writing')
FORCE = '--force' in sys.argv
errs = []
BAD = re.compile(r'research shows|statistics show|has been proven|studies show|experts agree', re.I)


def mod(name):
    spec = importlib.util.spec_from_file_location(name, os.path.join(ROOT, 'tools', name + '.py'))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def norm(s):
    s = s.replace('…', '...').replace('’', "'").lower()
    s = re.sub(r'\s+', ' ', s).strip()
    return s.strip(' .,!?:;—-').strip()


MULTI = [('thought of / pictured / imagined', '(?:thought of|pictured|imagined)'),
         ('located in / designed by / built in', '(?:located in|designed by|built in)'),
         ('regarded as / considered', '(?:regarded as|considered)'),
         ('the best / the most', 'the (?:best|most)'),
         ('features / would feature', '(?:features|would feature)'),
         ('can rival / compete with', '(?:can rival|can compete with)')]


def rx(piece):
    """A card piece as a regex: its "/" choices as choices, [Name] as any words."""
    s, keep = piece, []
    def hold(r):
        keep.append(r); return '\x00%d\x00' % (len(keep) - 1)
    for a, b in MULTI:
        if a in s: s = s.replace(a, hold(b))
    s = s.replace('[name]', hold('.+?'))
    s = re.sub(r"[\w'-]+(?:\s*/\s*[\w'-]+)+", lambda m: hold('(?:' + '|'.join(re.escape(x.strip()) for x in m.group(0).split('/')) + ')'), s)
    s = re.escape(s)
    s = re.sub(r'\\?\x00(\d+)\\?\x00', lambda m: keep[int(m.group(1))], s)
    return re.compile(s)


def pool(items):
    out = []
    for it in items:
        for seg in re.split(r'\.\.\.|…', it.replace('…', '...').lower()):
            n = norm(seg)
            if n: out.append(rx(n))
    return out


def ok(ph, P):
    n = norm(ph)
    return any(r.fullmatch(n) for r in P)


def txt(x):
    return x['t'] if isinstance(x, dict) else x


def flat(d):
    out = []
    if isinstance(d, dict):
        for v in d.values(): out += flat(v)
    elif isinstance(d, list):
        for v in d: out += flat(v) if isinstance(v, (dict, list)) and not (isinstance(v, dict) and 't' in v) else [txt(v)]
    elif isinstance(d, str):
        out.append(d)
    return out


def words(s):
    return len(re.sub(r'\[[a-z]:([^\]]+)\]', r'\1', s).split())


def marks(t):
    return re.findall(r'\[([a-z]):([^\]]+)\]', t)


def sentences(p):
    return [s for s in re.split(r'(?<=[.!?])\s+(?=[A-Z\'"«])', p) if s.strip()]


def check(task, key, band, paras, n_pass, P):
    t = ' '.join(paras); n = words(t)
    if len(paras) != n_pass: errs.append('%s %s %s: %d paragraphs, Pass has %d' % (task, key, band, len(paras), n_pass))
    if not 140 <= n <= 190: errs.append('%s %s %s: %d words' % (task, key, band, n))
    for k, ph in marks(t):
        if k != 'c' and not ok(ph, P): errs.append('%s %s %s: not on the cards: [%s:%s]' % (task, key, band, k, ph))
    if BAD.search(t): errs.append('%s %s %s: invented evidence' % (task, key, band))
    print('%-8s %-26s %-9s %3d words' % (task, key, band, n))


def guill(p):
    return re.sub(r'\[([a-z]):([^\]]+)\]', lambda m: m.group(2) if m.group(1) == 'c' else '«%s»' % m.group(2), p)


# ------------------------------------------------------------ articles
A = mod('article-bands').B
ac = json.load(open(os.path.join(W, 'articles', 'data', 'article-cards-models.json'), encoding='utf-8'))
AP = pool(flat(ac['shared']))
ap = os.path.join(W, 'articles', 'data', 'article-samples.json')
adata = json.load(open(ap, encoding='utf-8'))
for k, s in adata.items():
    if k == 'meta': continue
    if k not in A: errs.append('articles %s: not written yet' % k); continue
    for band in ('good', 'excellent'):
        check('articles', k, band, A[k][band], len(s['guided']), AP)
        s[band] = [{'label': g['label'], 'sentences': sentences(guill(p))} for g, p in zip(s['guided'], A[k][band])]

# ------------------------------------------------------------ reviews
RM = mod('review-bands'); R = RM.B
rc = json.load(open(os.path.join(W, 'reviews', 'data', 'reviews-cards-models.json'), encoding='utf-8'))
sh = rc['shared']
RSH = flat(sh['background']) + flat(sh['signpostFeature']) + flat(sh['view'])
for T in rc['types'].values():
    RSH += flat(T['open'].get('hinge', [])) + flat(T['close'].get('summary', [])) + flat(T['close'].get('stance', []))
rp = os.path.join(W, 'reviews', 'data', 'samples.json')
rdata = json.load(open(rp, encoding='utf-8'))
for k, s in rdata.items():
    if k == 'meta': continue
    if k not in R: errs.append('reviews %s: not written yet' % k); continue
    T = rc['types'].get(RM.TYPE.get(k) or '', {})
    P = pool(RSH + flat(T.get('open', {}).get('aim', [])) + flat(T.get('argue', {})) + flat(T.get('close', {}).get('verdict', [])))
    for band in ('good', 'excellent'):
        check('reviews', k, band, R[k][band], len(s['guided']), P)
        s[band] = [{'label': g['label'], 'sentences': sentences(guill(p))} for g, p in zip(s['guided'], R[k][band])]

# ------------------------------------------------------------ reports
PM = mod('report-bands'); PB = PM.B
pc = json.load(open(os.path.join(W, 'reports', 'data', 'reports-cards-models.json'), encoding='utf-8'))
psh = pc['shared']
PSH = flat(psh['background']) + flat(psh['signpostFeature']) + flat(psh['view']) + flat(psh['method'])
for T in pc['types'].values():
    PSH += flat(T['close'])
SEC = re.compile(r'section-heading">([^<]+)</div><div\s+class="section-content">(.*?)</div></div>', re.S)
CLS = {'a': 'formal', 'd': 'discourse', 'o': 'discourse', 'f': 'discourse', 'r': 'recommend'}


def html(heads, paras):
    def span(p):
        return re.sub(r'\[([a-z]):([^\]]+)\]', lambda m: m.group(2) if m.group(1) == 'c' else '<span  class="%s">%s</span>' % (CLS[m.group(1)], m.group(2)), p)
    return '\n\n'.join('<div  class="report-section"><div  class="section-heading">%s</div><div  class="section-content">%s</div></div>' % (h, span(p)) for h, p in zip(heads, paras))


pp = os.path.join(W, 'reports', 'data', 'report-samples.json')
pdata = json.load(open(pp, encoding='utf-8'))
for r in pdata['reports']:
    k = r['id']
    if k not in PB: errs.append('reports %s: not written yet' % k); continue
    T = pc['types'][PM.TYPE[k]]
    P = pool(PSH + flat(T['open']) + flat(T['argue']))
    heads = [h.strip() for h, _ in SEC.findall(r['styles']['guided'])]
    for band in ('good', 'excellent'):
        check('reports', k, band, PB[k][band], len(heads), P)
        r['styles'][band] = html(heads, PB[k][band])

if errs:
    print('\n'.join(errs))
    if not FORCE: sys.exit('\n%d to fix; nothing written.' % len(errs))
for p, d in ((ap, adata), (rp, rdata), (pp, pdata)):
    with open(p, 'w', encoding='utf-8') as f:
        f.write(json.dumps(d, indent=1, ensure_ascii=False))
print('written: article-samples.json, reviews samples.json, report-samples.json')
