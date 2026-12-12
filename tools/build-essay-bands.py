"""Write the essays' Good (Band 4) and Excellent (Band 5) answers into skills/writing/essays/data/samples.json.

11 Dec 2026 (the owner: "why not the models become pass, good, excellent… because this is bands 3, 4 and 5";
then "the samples have to be faithful to the model cards otherwise we fix one thing and cause a crack
somewhere else"). Pass is the Guided answer (Answer A), as it stands. Good and Excellent are written by hand in
tools/essay-bands-*.py and this script checks each one before it lands:
  - every signpost, background, view, stance, aim, key and verdict phrase ([d:], [o:], [f:]) comes from the
    essay model cards (skills/writing/essays/data/essay-cards-models.json): shared pools and the essay's own type;
  - 140 to 190 words;
  - no invented evidence (research shows, statistics show, it has been proven).
They land as styles.good and styles.excellent; every page that reads the old keys reads them as before.
Run tools/build-samples-gallery.py afterwards. Never edit those two keys by hand.
"""
import json, os, re, sys, importlib.util

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W = os.path.join(ROOT, 'skills', 'writing', 'essays', 'data')
B = {}
for n in (1, 2, 3, 4):
    p = os.path.join(ROOT, 'tools', 'essay-bands-%d.py' % n)
    if os.path.exists(p):
        spec = importlib.util.spec_from_file_location('eb%d' % n, p)
        m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
        B.update(m.B)

cards = json.load(open(os.path.join(W, 'essay-cards-models.json'), encoding='utf-8'))
TYPE = {'Opinion': 'opinion', 'For & Against': 'for-against', 'Problem-Solution': 'problem-solution',
        'Cause & Effect': 'cause-effect', 'Agree & Disagree': 'agree-disagree', 'Speculation & Trends': 'speculation-trends'}


def norm(s):
    return re.sub(r'\s+', ' ', s.strip().rstrip(',').strip().lower())


def pool(t):
    """Every card phrase an essay of this type may use, cut at its slots (…)."""
    sh = cards['shared']; ty = cards['types'][t]
    items = list(sh['background']) + sum(sh['signpost'].values(), []) + sum(sh['view'].values(), [])
    items += ty['open']['aim'] + ty['open'].get('hinge', [])
    for k, v in ty['argue'].items():
        if k.startswith('key'): items += v
    for k in ('summary', 'stance', 'verdict'): items += ty['close'][k]
    out = set()
    for it in items:
        for seg in re.split(r'\.\.\.|…', it):
            if norm(seg): out.add(norm(seg).rstrip('.'))
    return out


TURN = {norm(x) for x in cards['shared']['signpost']['turn']}
CLS = {'d': 'discourse', 'o': 'opinion', 'f': 'frame', 'c': 'causal'}
BAD = re.compile(r'research shows|statistics show|has been proven|studies show', re.I)


def html(paras):
    return ''.join('<p>' + re.sub(r'\[([dofc]):([^\]]+)\]', lambda m: "<span class='%s'>%s</span>" % (CLS[m.group(1)], m.group(2)), p) + '</p>' for p in paras)


def words(paras):
    return len(re.sub(r'\[[dofc]:([^\]]+)\]', r'\1', ' '.join(paras)).split())


p = os.path.join(W, 'samples.json')
raw = open(p, encoding='utf-8').read()
data = json.loads(raw)
errs = []
for e in data['opinion']:
    b = B.get(e['id'])
    if not b:
        errs.append('%s: not written yet' % e['id']); continue
    P = pool(TYPE[e['essayType']])
    for band in ('good', 'excellent'):
        paras = b[band]
        n = words(paras)
        if not 140 <= n <= 190: errs.append('%s %s: %d words' % (e['id'], band, n))
        if len(paras) != 5: errs.append('%s %s: %d paragraphs' % (e['id'], band, len(paras)))
        for k, ph in re.findall(r'\[([dof]):([^\]]+)\]', ' '.join(paras)):
            if norm(ph).rstrip('.') not in P: errs.append('%s %s: not on the cards: [%s:%s]' % (e['id'], band, k, ph))
        if BAD.search(' '.join(paras)): errs.append('%s %s: invented evidence' % (e['id'], band))
        # 11 Dec 2026 (an outside re-check: "Apart from that, another key point is that" in the top band contradicts its
        # own box, every linker does a real job): an Excellent paragraph opens on its key phrase alone; a signpost stays
        # before it only when it turns the argument (On the other hand, That being said…)
        if band == 'excellent':
            for x in paras:
                m = re.match(r'\[d:([^\]]+)\] \[f:', x)
                if m and norm(m.group(1)) not in TURN: errs.append('%s excellent: a signpost doubles its key phrase: %s' % (e['id'], m.group(1)))
        e['styles'][band] = html(paras)
for x in errs: print(x)
if any('not written' not in x for x in errs) and '--force' not in sys.argv:
    sys.exit('Not written: fix the lines above.')
open(p, 'w', encoding='utf-8').write(json.dumps(data, ensure_ascii=False, indent=1) + '\n')
print('essays', sum(1 for e in data['opinion'] if 'good' in e['styles']), 'with Good and Excellent')
