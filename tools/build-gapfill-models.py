#!/usr/bin/env python3
"""The Gap-fill's cards from the models (8 Dec 2026, the owner: "the original idea of this activity was that it is done
with full expressions taken from the models and the blank focuses on a key word practising the key expressions… hooks,
thesis, body 1, body 2, body 3, conclusion… this activity embodies the idea of the ladder but refined").

One card a text: each task's Answer A (the Guided version in data/writing/samples/<task>.json), its key sentences whole,
the «key expression» in bold, one key word of it blank (its first letter given). The key word is the phrase bank's own
[ ] word when the expression is in the bank (data/writing/phrases-by-job.json), else its longest content word.
Essays: Opening sentence, Essay aim, First point, Second point, Your own idea, Conclusion (the opening paragraph's two
sentences, then each paragraph's first marked sentence). Other tasks: every marked sentence in reading order, six at
most, each named by its paragraph. Stories keep their kinds of word (story-words.json), so they are not built here.

Writes data/writing/gapfill-models.json. Run it again whenever the samples change; never edit the JSON by hand."""
import json, re, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TASKS = ['essays', 'emails', 'articles', 'reviews', 'reports']
STOP = set('about above after again also although among another because been before being below between both could does doing '
           'during each either every from further have having here into itself just more most much must neither other ought over '
           'same should since some such than that their theirs them then there these they this those through under until very were '
           'what when where whether which while whom whose will with within without would your yours write writing'.split())
ESSAY = ['Opening sentence', 'Essay aim', 'First point', 'Second point', 'Your own idea', 'Conclusion']

bank = json.load(open(os.path.join(ROOT, 'data/writing/phrases-by-job.json')))
norm = lambda s: re.sub(r'\s+', ' ', re.sub(r"[^a-z' ]", ' ', s.lower().replace('’', "'"))).strip()
BANK = []
for j in bank['jobs']:
    for p in j['phrases']:
        m = re.search(r'\[([^\]]+)\]', p['t'])
        if not m: continue
        fixed = p['t'].split('…')[0] if p['t'].index('[') < (p['t'].find('…') if '…' in p['t'] else 10**6) else p['t']
        f = norm(fixed.replace('[', '').replace(']', ''))
        if len(f.split()) >= 2: BANK.append((f, m.group(1)))
BANK.sort(key=lambda x: -len(x[0]))

def key_of(phrase):
    n = norm(phrase)
    for f, k in BANK:
        if f in n and re.search(r'\b' + re.escape(k) + r'\b', phrase, re.I): return k, True
    words = [w for w in re.findall(r"[A-Za-z']+", phrase) if len(w) >= 4 and w.lower() not in STOP and "'" not in w]
    if not words: words = [w for w in re.findall(r'[A-Za-z]+', phrase) if len(w) >= 3]
    if not words: return None, False
    best = max(words[1:] or words, key=len) if len(words) > 1 else words[0]
    return best, False

def sentences(text):
    return [s for s in re.split(r'(?<=[.!?])\s+(?=[«A-Z"\'])', text.strip()) if s]

def line(sent, label):
    phrases = re.findall(r'«([^»]+)»', sent)
    if not phrases: return None
    picks = [(p, key_of(p)) for p in phrases]
    picks = [x for x in picks if x[1][0]]
    if not picks: return None
    p, (k, inbank) = sorted(picks, key=lambda x: (not x[1][1], -len(x[0])))[0]
    # keep only the chosen expression marked, its key word in [ ]
    s = sent
    for q in phrases:
        if q != p: s = s.replace('«' + q + '»', q, 1)
    inner = re.sub(r'\b' + re.escape(k) + r'\b', '[' + k + ']', p, count=1)
    s = s.replace('«' + p + '»', '«' + inner + '»', 1)
    if '[' not in s: return None
    return {'label': label, 't': s}

out = {'note': 'Built by tools/build-gapfill-models.py from the samples (Answer A) and the phrase bank. Never edit by hand.', 'tasks': {}}
for task in TASKS:
    d = json.load(open(os.path.join(ROOT, 'data/writing/samples/%s.json' % task)))
    cards = []
    for t in d['texts']:
        g = next((v for v in t['versions'] if v['label'] == 'Guided'), None)
        if not g: continue
        paras = [(p[0], p[1]) if isinstance(p, list) else (None, p) for p in g['paras']]
        lines = []
        if task == 'essays':
            first = [s for s in sentences(paras[0][1]) if '«' in s][:2]
            picks = first + [next((s for s in sentences(p[1]) if '«' in s), None) for p in paras[1:]]
            for lab, s in zip(ESSAY, picks):
                if s: lines.append(line(s, lab))
        else:
            n = len(paras)
            for i, (head, text) in enumerate(paras):
                lab = head or ('Opening' if i == 0 else 'Ending' if i == n - 1 else 'Paragraph %d' % (i + 1))
                for s in sentences(text):
                    if '«' in s: lines.append(line(s, lab))
            lines = [x for x in lines if x][:6]
        lines = [x for x in lines if x]
        if len(lines) >= 3:
            cards.append({'id': t['id'], 'name': t['title'], 'kind': t.get('kind', ''), 'q': t.get('question', ''), 'lines': lines})
    out['tasks'][task] = cards
    print(task, len(cards), 'cards', [len(c['lines']) for c in cards])
# ONE PART AT A TIME (8 Dec 2026, the owner: "another pill to test 5 hooks, thesis, body 1, body 2…"): an essay part's pool is every
# Answer A's sentence for that part plus the Phrase ladder's belts (data/writing/phrase-ladder.json: five ways of saying each move in
# one topic), since Answer A opens 24 of 26 essays with the same expression by design; the page deals no expression twice on a card.
lad = json.load(open(os.path.join(ROOT, 'data/writing/phrase-ladder.json')))['tasks']['essay']['jobs']
LMAP = {'hook': 'Opening sentence', 'weigh': 'Essay aim', 'reason1': 'First point', 'reason2': 'Second point', 'otherside': 'Second point',
        'ownidea': 'Your own idea', 'conclusion': 'Conclusion'}
parts = {}
for c in out['tasks']['essays']:
    for l in c['lines']: parts.setdefault(l['label'], []).append({'t': l['t'], 'label': c['name']})
for job, part in LMAP.items():
    for b in (lad.get(job) or {}).get('belt', []):
        segs = re.findall(r'\{([^}]*)\}', b); keyed = next((x for x in segs if '[' in x), None)
        if not keyed: continue
        t = b.replace('{' + keyed + '}', '«' + keyed + '»', 1)
        t = re.sub(r'\{([^}]*)\}', r'\1', t)
        parts.setdefault(part, []).append({'t': t, 'label': 'Phones in class'})
out['parts'] = {'essays': parts}
print('essay parts', {k: len(v) for k, v in parts.items()})
json.dump(out, open(os.path.join(ROOT, 'data/writing/gapfill-models.json'), 'w'), ensure_ascii=False, indent=1)
