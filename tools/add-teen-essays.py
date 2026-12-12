#!/usr/bin/env python3
"""Write the five teenage essays of tools/teen-essays.py into every essay data file, in the places of the five adult
questions they replace, and reword the four questions Cambridge publishes word for word (12 Dec 2026).
Run once; then run the builders (see the list printed at the end). Safe to run again: an id already replaced is
written afresh, a question already reworded is left as it is."""
import json, os, re, importlib.util

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W = os.path.join(ROOT, 'skills', 'writing', 'essays', 'data')
spec = importlib.util.spec_from_file_location('te', os.path.join(ROOT, 'tools', 'teen-essays.py'))
T = importlib.util.module_from_spec(spec); spec.loader.exec_module(T)
E, REPLACE, REWORD = T.E, T.REPLACE, T.REWORD
NEWOF = dict(REPLACE); NEWOF.update({v: v for v in REPLACE.values()})   # old or new id → new id

CLS = {'d': 'discourse', 'o': 'opinion', 'f': 'frame', 'c': 'causal'}
MOVE = lambda i: 'open' if i == 0 else 'close' if i == 4 else 'argue'


def html(ps):
    return ''.join('<p>' + re.sub(r'\[([dofc]):([^\]]+)\]', lambda m: "<span class='%s'>%s</span>" % (CLS[m.group(1)], m.group(2)), p) + '</p>' for p in ps)


def plain(p):
    return re.sub(r'\[[dofc]:([^\]]+)\]', r'\1', p)


def sents(p):
    return [s for s in re.split(r'(?<=[.!?])\s+(?=[A-Z])', plain(p).strip()) if s]


def topics(ps):
    out = []
    for i, p in enumerate(ps):
        m = re.search(r'\[([dfo]):([^\]]+)\]', p)
        if m: out.append({'function': 'teen/' + CLS[m.group(1)], 'move': MOVE(i), 'span': m.group(2).strip(' ,'), 'confidence': 0.9})
    return out


def points(e):
    return [e['notes'][0], e['notes'][1], e['notes'][2] + ' (your own idea)']


def load(name):
    return json.load(open(os.path.join(W, name), encoding='utf-8'))


def save(path, d, indent):
    open(path, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=indent) + '\n')


def indent_of(path):
    s = open(path, encoding='utf-8').read(40)
    m = re.search(r'\n( +)"', s)
    return len(m.group(1)) if m else None


# the old texts, to find their copies in the model files (they carry no id)
OLD = {}
for e in load('samples.json')['opinion']:
    if e['id'] in REPLACE:
        OLD[e['id']] = {k: [plain(re.sub(r"<span class='(\w)\w*'>(.*?)</span>", r'[\1:\2]', x)) for x in re.findall(r'<p>(.*?)</p>', v)]
                        for k, v in e['styles'].items()}

# 1 · samples.json
p = os.path.join(W, 'samples.json'); d = load('samples.json')
for i, e in enumerate(d['opinion']):
    n = NEWOF.get(e['id'])
    if not n: continue
    x = E[n]
    d['opinion'][i] = {'id': n, 'title': x['title'], 'topic': x['topic'], 'essayType': x['essayType'], 'question': x['question'],
                       'writingPoints': points(x),
                       'styles': {k: html(x[k]) for k in ('guided', 'default', 'alternative1', 'alternative2')},
                       'topics': {k: topics(x[k]) for k in ('default', 'alternative1', 'alternative2')}}
save(p, d, indent_of(p))

# 2 · the two older sample files (no page reads them now; kept in step so nothing adult lingers)
for f in ('incomplete-essay-samples.json', 'essay-samples-remaining.json'):
    p = os.path.join(W, f); d = load(f)
    for i, e in enumerate(d['opinion']):
        n = NEWOF.get(e['id'])
        if not n: continue
        x = E[n]
        d['opinion'][i] = {'id': n, 'title': x['title'], 'topic': x['topic'], 'essayType': x['essayType'], 'question': x['question'],
                           'writingPoints': points(x), 'styles': {k: html(x[k]) for k in ('default', 'alternative1', 'alternative2')}}
    save(p, d, indent_of(p))

# 3 · essay-questions.json
p = os.path.join(W, 'essay-questions.json'); d = load('essay-questions.json')
for i, q in enumerate(d['questions']):
    n = NEWOF.get(q['id'])
    if not n: continue
    x = E[n]
    d['questions'][i] = {'id': n, 'topic': x['short'], 'topicShort': x['topicShort'], 'topicPhrase': x['topicPhrase'], 'essayType': x['type'],
                         'context': x['context'], 'mainQuestion': x['question'],
                         'writingPoints': [x['notes'][0], x['notes'][1], '………………………… (your own idea)'],
                         'suggestedOwnIdeas': x['ideas'], 'relatedTopics': x['related'], 'claim': x['claim'], 'counterpoint': x['counterpoint']}
save(p, d, indent_of(p))


def rekey(dct, make):
    out = {}
    for k, v in dct.items():
        n = NEWOF.get(k)
        if n: out[n] = make(n)
        else: out[k] = v
    return out


# 4 · ideas.json (the plan's skeleton)
def idea(n):
    x = E[n]
    sk = [{'title': t, 'notes': [dict({'marker': m, 'text': tx}, **({'move': mv[0], 'moveConfidence': 'high'} if mv else {})) for (m, tx, *mv) in ns]}
          for t, ns in x['skeleton']]
    return {'id': n, 'topic': x['topic'], 'essayType': x['essayType'], 'context': x['context'], 'question': x['question'],
            'writingPoints': points(x), 'skeleton': sk, 'magic_verbs': x['verbs']}
p = os.path.join(W, 'ideas.json'); d = load('ideas.json'); d['opinion'] = rekey(d['opinion'], idea); save(p, d, indent_of(p))


# 5 · essay-plan-data.json
def plan(n):
    x = E[n]; secs = []
    for j, (title, para, (_, ns)) in enumerate(zip(x['plan'], x['default'], x['skeleton'])):
        ss = sents(para)
        secs.append({'num': j + 1, 'title': title, 'phrase': ss[0], 'idea': ss[1] if len(ss) > 1 else '',
                     'bullets': [re.sub('[«»]', '', t) for (_, t, *__) in ns]})
    return {'id': n, 'label': x['short'], 'question': x['question'], 'sections': secs}
p = os.path.join(W, 'essay-plan-data.json'); d = load('essay-plan-data.json'); d = rekey(d, plan); save(p, d, indent_of(p))

# 6 · samples-build.json (the paragraph builder's sentences)
LAB = ['Introduction', 'Body Paragraph 1', 'Body Paragraph 2', 'Body Paragraph 3', 'Conclusion']
p = os.path.join(W, 'samples-build.json'); d = load('samples-build.json')
d = rekey(d, lambda n: [{'label': l, 'sentences': sents(pa)} for l, pa in zip(LAB, E[n]['default'])]); save(p, d, indent_of(p))

# 7 · the model files (games and the older slides): a sample is the old text if its first paragraph is
MODELS = ['skills/writing/games/data/essays-models.json', 'skills/writing/essays/data1/essays-models.json', 'skills/writing/essays/data1/essay-models.json']
first = {}
for o, st in OLD.items():
    for k, ps in st.items():
        if ps: first[ps[0].strip()] = (o, k)
for f in MODELS:
    p = os.path.join(ROOT, f); d = json.load(open(p, encoding='utf-8')); hit = 0
    for s in d['samples']:
        ps = s.get('paragraphs') or []
        key = first.get((ps[0].get('text') or '').strip()) if ps else None
        if not key: continue
        o, k = key; x = E[REPLACE[o]]
        src = x[k if k in x else 'default']
        for para, txt in zip(ps, src): para['text'] = plain(txt)
        if s.get('guided'): s['topic'] = x['title']
        elif 'topic' in s: s['topic'] = x['topic']
        hit += 1
    save(p, d, indent_of(p)); print(f, hit, 'replaced')

# 8 · the hand-written tables in the builders and the topic list
def sub(path, pairs):
    s = open(path, encoding='utf-8').read()
    for a, b in pairs:
        if a in s: s = s.replace(a, b)
    open(path, 'w', encoding='utf-8').write(s)

OWN = {'school-uniform': ('designer clothes', 1, 'my school bag', 'O'), 'phones-school': ('paying attention', 1, 'my new phone', 'S'),
       'city-countryside': ('cinemas and clubs', 1, 'my holiday in Paris', 'S'), 'part-time-jobs': ('pocket money', 1, 'famous millionaires', 'O'),
       'homework': ('revising at home', 1, 'school buildings', 'O')}
s = open(os.path.join(ROOT, 'tools', 'build-skills-board.py'), encoding='utf-8').read()
for o, n in REPLACE.items():
    s = re.sub(r"'%s': \([^\n]*\),?\n" % re.escape(o), lambda m, n=n: "'%s': %r,\n" % (n, OWN[n]), s)
open(os.path.join(ROOT, 'tools', 'build-skills-board.py'), 'w', encoding='utf-8').write(s)

SAY = {'school-uniform': ('DIVIDE', 'Few people would deny that school uniforms ___ teenagers.',
                          ['divide opinion among', 'divide opinions among', 'divide opinion amongst', 'are a topic that divides', 'are something that divides']),
       'phones-school': ('PART', "Few people would deny that mobile phones ___ every teenager's life.",
                         ['have become part of', 'are now part of', 'have become a part of', 'are part of', 'are a part of', 'have become an important part of', 'are an important part of']),
       'city-countryside': ('EFFECT', 'Few people would deny that where you grow up ___ who you become.',
                            ['has an effect on', 'has a big effect on', 'has a great effect on', 'has a strong effect on', 'has a huge effect on', 'has a real effect on', 'has an important effect on']),
       'part-time-jobs': ('KEEN', 'Few people would deny that many teenagers ___ some money of their own.',
                          ['are keen to earn', 'are keen to have', 'are very keen to earn', 'are really keen to earn', 'would be keen to earn']),
       'homework': ('LIKED', 'Few people would deny that homework ___ parts of school life.',
                    ['is one of the least liked', 'is among the least liked'])}
p = os.path.join(ROOT, 'tools', 'build-say-it-another-way.py'); s = open(p, encoding='utf-8').read()
for o, n in REPLACE.items():
    k, fr, acc = SAY[n]
    s = re.sub(r" '%s': \(.*?\]\),\n" % re.escape(o), lambda m: " '%s': (%r, %r,\n   %r),\n" % (n, k, fr, acc), s, flags=re.S)
open(p, 'w', encoding='utf-8').write(s)

p = os.path.join(ROOT, 'tools', 'writing-topics.js'); s = open(p, encoding='utf-8').read()
s = s.replace("'work-money-enjoyment': 'Work', 'self-employment': 'Work', 'work-from-home': 'Work',", "'part-time-jobs': 'Work',")
s = s.replace("'learning-languages': 'School', 'learning-history': 'School', 'gap-year': 'School', 'online-learning': 'School',",
              "'learning-languages': 'School', 'learning-history': 'School', 'online-learning': 'School', 'school-uniform': 'School', 'homework': 'School',")
s = s.replace("'technology-social-interaction': 'Technology',", "'technology-social-interaction': 'Technology', 'phones-school': 'Technology',")
s = s.replace("'friends-vs-family': 'People',", "'friends-vs-family': 'People', 'city-countryside': 'People',")
s = s.replace("        'sports-money': 'Sport', 'school-sports': 'Sport' }", "        'school-sports': 'Sport' }")
open(p, 'w', encoding='utf-8').write(s)

# 9 · the four Cambridge questions in our own words, in every file that holds them
def reword(o):
    if isinstance(o, dict):
        r = REWORD.get(o.get('id'))
        if r:
            for k in ('question', 'mainQuestion'):
                if k in o: o[k] = r[0]
            if isinstance(o.get('writingPoints'), list):
                o['writingPoints'] = [r[1].get(w, w) for w in o['writingPoints']]
        for v in o.values(): reword(v)
    elif isinstance(o, list):
        for v in o: reword(v)
for f in ('samples.json', 'incomplete-essay-samples.json', 'essay-samples-remaining.json', 'essay-questions.json', 'ideas.json', 'essay-plan-data.json'):
    p = os.path.join(W, f); d = load(f)
    if f == 'essay-plan-data.json':
        for k, r in REWORD.items():
            if k in d: d[k]['question'] = r[0]
    reword(d); save(p, d, indent_of(p))
print('done: now run build-essay-bands.py, build-samples-gallery.py, build-say-it-another-way.py, build-skills-board.py,',
      'build-words-board.py, guided-into-games.py, build-gapfill-models.py, build-compare.py and the dictation build')
