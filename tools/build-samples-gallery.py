#!/usr/bin/env python3
"""Build data/writing/samples/<task>.json for the Samples gallery (skills/writing/samples.html).

One shape for the six tasks, from each task's own samples and questions files (1 Dec 2026):
  {task: [{id, title, kind, question, context, points, versions: [{label, paras: [[heading|None, text]]}]}]}
The Guided answer first, then the samples as Option 1-3 (CLAUDE.md: Every task's Full answer opens on
its Guided version). Run it again whenever a samples or questions file changes.
"""
import html, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W = os.path.join(ROOT, 'skills', 'writing')


def load(*p):
    with open(os.path.join(W, *p), encoding='utf-8') as f:
        return json.load(f)


MARKED = ('discourse', 'opinion', 'causal', 'frame', 'recommend', 'formal')


def plain(s, keep=False):
    """Text only. keep=True keeps the X-ray: an authored key expression comes out as «…» (1 Dec 2026)."""
    s = re.sub(r'<br\s*/?>', ' ', s)
    if keep:
        for _ in range(4):   # innermost first
            s = re.sub(r"<span\s+class=['\"](?:%s)['\"]\s*>([^<]*)</span>" % '|'.join(MARKED), r'«\1»', s)
    s = re.sub(r'<[^>]+>', '', s)
    s = html.unescape(s)
    if not keep:
        s = s.replace('«', '').replace('»', '')
    s = re.sub(r'»(\s*)«', r'\1', s)
    return re.sub(r'\s+', ' ', s).strip()


def markers(page):
    """The key expressions a Full answer page marked (its DM list), longest first."""
    src = open(os.path.join(W, page), encoding='utf-8').read()
    m = re.search(r'const DM\s*=\s*\[(.*?)\];', src, re.S)
    if not m:
        return []
    out = [a or b for a, b in re.findall(r"'((?:[^'\\]|\\.)*)'|\"((?:[^\"\\]|\\.)*)\"", m.group(1))]
    return sorted({x.replace("\\'", "'") for x in out if x.strip()}, key=len, reverse=True)


def xray(text, dm):
    """Mark each expression of the page's list where it stands as a phrase, never inside a mark."""
    for e in dm:
        parts = re.split(r'(«[^»]*»)', text)
        rx = re.compile(r'(?<![A-Za-z])(' + re.escape(e) + r')(?![A-Za-z])')
        text = ''.join(p if p.startswith('«') else rx.sub(r'«\1»', p) for p in parts)
    return text


def from_html(h):
    """Essay and report styles are HTML: paragraphs, or report sections with a heading."""
    out = []
    secs = re.findall(r'class="section-heading">(.*?)</div>\s*<div\s+class="section-content">(.*?)</div>\s*</div>', h, re.S)
    if secs:
        return [[plain(a), plain(b, True)] for a, b in secs if plain(b)]
    for p in re.split(r'</p>', h):
        t = plain(p, True)
        if t:
            out.append([None, t])
    return out


def from_sentences(blocks, dm=()):
    return [[None, xray(' '.join(b.get('sentences', [])), dm)] for b in blocks if b.get('sentences')]


def versions(pairs):
    out, n = [], 0
    for key, paras in pairs:
        if not paras:
            continue
        if key == 'guided':
            out.append({'label': 'Guided', 'paras': paras})
        else:
            n += 1
            out.append({'label': 'Option %d' % n, 'paras': paras})
    return out


# Why each band is that band, in the four criteria Cambridge marks, in a pupil's words (criticism-free: what each does)
BANDS = [
    {'label': 'Pass', 'band': 3, 'notes': [
        ['Content', 'Both notes and an idea of its own, one in each paragraph.'],
        ['Communicative Achievement', 'Formal and polite; the writer’s view is clear from the start.'],
        ['Organisation', 'A clear plan with simple linkers, such as Firstly and Finally.'],
        ['Language', 'Accurate sentences built on safe, ready-made phrases.']],
     'aside': 'A real Band 3 script usually has a few slips. This one is kept clean so you can copy from it safely.'},
    {'label': 'Good', 'band': 4, 'notes': [
        ['Content', 'Every note is covered, and each point is explained with a reason, an example or a result.'],
        ['Communicative Achievement', 'Formal, and the writer’s view runs through every paragraph.'],
        ['Organisation', 'The linkers change from paragraph to paragraph, and so does the kind of support.'],
        ['Language', 'A range of phrases from the model cards, used accurately and never repeated.']]},
    {'label': 'Excellent', 'band': 5, 'notes': [
        ['Content', 'Every point is developed, not only stated, and tied back to the question.'],
        ['Communicative Achievement', 'It holds the reader: real-life details, a fair word for the other side, and a view clear to the end.'],
        ['Organisation', 'Ideas lead into each other, and every linker does a real job.'],
        ['Language', 'Less common words and longer sentences, used naturally and accurately.']]},
]
ASIDE = BANDS[0]['aside']
BANDS[1]['cmp'] = 'the same plan, more varied linkers and support'
BANDS[2]['cmp'] = 'each point developed further'
# Emails and stories (11 Dec 2026): the same three bands, in each task's own terms
EBANDS = [
    {'label': 'Pass', 'band': 3, 'aside': ASIDE, 'notes': [
        ['Content', 'All three notes, one in each paragraph.'],
        ['Communicative Achievement', 'Formal or friendly, as the task asks, from the greeting to the sign-off.'],
        ['Organisation', 'A clear plan: the reason for writing, a paragraph a note, a closing line.'],
        ['Language', 'Accurate sentences built on safe, ready-made phrases.']]},
    {'label': 'Good', 'band': 4, 'cmp': 'the same notes, more varied phrases and details', 'notes': [
        ['Content', 'Every note is covered, each with a reason, an example or a detail.'],
        ['Communicative Achievement', 'The register never slips, and the reader knows exactly what you want.'],
        ['Organisation', 'The linkers change from paragraph to paragraph.'],
        ['Language', 'A range of phrases from the model cards, used accurately and never repeated.']]},
    {'label': 'Excellent', 'band': 5, 'cmp': 'each note developed with real details', 'notes': [
        ['Content', 'Every note is developed with details the reader can picture.'],
        ['Communicative Achievement', 'It sounds like a real person writing to a real reader: polite or warm, and always clear.'],
        ['Organisation', 'Ideas lead into each other, and every linker does a real job.'],
        ['Language', 'Less common words and longer sentences, used naturally and accurately.']]},
]
SBANDS = [
    {'label': 'Pass', 'band': 3, 'aside': ASIDE, 'notes': [
        ['Content', 'It starts with the given sentence and includes both things the task asks for.'],
        ['Communicative Achievement', 'A story a magazine reader can follow, with a clear ending.'],
        ['Organisation', 'Four stages: the scene, the action, the tension, the ending.'],
        ['Language', 'Accurate past tenses and safe, ready-made story words.']]},
    {'label': 'Good', 'band': 4, 'cmp': 'the same start, more B2 story words', 'notes': [
        ['Content', 'Both things the task asks for are part of the plot, not just mentioned.'],
        ['Communicative Achievement', 'It shows feelings instead of naming them, and keeps the reader guessing.'],
        ['Organisation', 'Time words move the story on, from paragraph to paragraph.'],
        ['Language', 'B2 story words from the model cards: vivid verbs, feelings shown, speech verbs.']]},
    {'label': 'Excellent', 'band': 5, 'cmp': 'two or three ambitious words, used sparingly', 'notes': [
        ['Content', 'Every detail matters to the story, and the ending looks back on what it meant.'],
        ['Communicative Achievement', 'It holds the reader from the first line to the last.'],
        ['Organisation', 'The tension builds to one moment, then the story comes to rest.'],
        ['Language', 'Two or three ambitious words from the cards, used naturally among accurate B2 language.']]},
]

G = {}

# Essays
G['essays'] = []
for e in load('essays', 'data', 'samples.json')['opinion']:
    st = e.get('styles', {})
    G['essays'].append({'id': e['id'], 'title': e['title'], 'kind': e.get('essayType', ''), 'question': e['question'],
        'context': 'In your English class you have been talking about this. Now your English teacher has asked you to write an essay.',
        'points': e.get('writingPoints', []),
        'versions': versions([(k, from_html(st[k])) for k in ('guided', 'default', 'alternative1', 'alternative2') if k in st])})
    # PASS · GOOD · EXCELLENT (11 Dec 2026, the owner: "bands 3, 4 and 5"): the gallery shows three answers to the same
    # question, one a band; the Options stay in `versions` for the games, which read them
    if st.get('good') and st.get('excellent'):
        G['essays'][-1]['bands'] = [dict(b, paras=from_html(st[k])) for k, b in zip(('guided', 'good', 'excellent'), BANDS)]

# Emails and letters: two registers, questions in two files
qf = {q['id']: q for q in load('emails', 'data', 'emails-questions-formal.json')['questions']}
qi = {q['id']: q for q in load('emails', 'data', 'emails-questions-informal.json')['emails']}
G['emails'] = []
es = load('emails', 'data', 'email-samples.json')
dm = markers('emails/email-sample.html')
for reg, qs in (('formal', qf), ('informal', qi)):
    for i, s in es.get(reg, {}).items():
        q = qs.get(i, {})
        qd = q.get('questionData', q)
        G['emails'].append({'id': reg + '-' + i, 'title': s['title'], 'kind': reg.capitalize(), 'question': qd.get('question', ''),
            'context': qd.get('context', ''), 'points': qd.get('keyPoints', []),
            'versions': versions([(k, from_sentences(s[k], dm)) for k in ('guided', 'default') if k in s])})
        if s.get('good') and s.get('excellent'):   # Pass · Good · Excellent (tools/build-email-story-bands.py)
            G['emails'][-1]['bands'] = [dict(b, paras=from_sentences(s[k], dm)) for k, b in zip(('guided', 'good', 'excellent'), EBANDS)]

# Articles
aq = {q['id']: q for q in load('articles', 'data', 'article-questions.json')['questions']}
dm = markers('articles/article-sample.html')
G['articles'] = []
for i, s in load('articles', 'data', 'article-samples.json').items():
    if i == 'meta':
        continue
    q = aq.get(i, {})
    G['articles'].append({'id': i, 'title': s['title'], 'kind': s.get('type', ''), 'question': q.get('question', ''),
        'context': q.get('print', ''), 'points': [],
        'versions': versions([(k, from_sentences(s[k], dm)) for k in ('guided', 'default', 'alternative1', 'alternative2') if k in s])})

# Reviews
rq = {q['id']: q for q in load('reviews', 'data', 'review-questions.json')['questions']}
dm = markers('reviews/review-sample.html')
G['reviews'] = []
for i, s in load('reviews', 'data', 'samples.json').items():
    q = rq.get(i, {})
    G['reviews'].append({'id': i, 'title': q.get('topic', i), 'kind': q.get('type', ''), 'question': q.get('question', ''),
        'context': ' '.join(x for x in (q.get('context', ''), q.get('announcement', '')) if x), 'points': q.get('keyPoints', []),
        'versions': versions([(k, from_sentences(s[k], dm)) for k in ('guided', 'default', 'alternative1', 'alternative2') if k in s])})

# Stories
nq = {q['title']: q for q in load('narrative', 'data', 'narrative-questions.json')['questions']}
G['story'] = []
for s in load('narrative', 'data', 'narrative-samples.json')['samples']:
    q = nq.get(s['title'], {})
    paras = lambda L: [[None, plain(p['text'], True)] + ([plain(p['note'])] if p.get('note') else []) for p in (L or []) if p.get('text')]
    G['story'].append({'id': s['id'], 'title': s['title'], 'kind': 'Story', 'question': s.get('question', ''),
        'context': q.get('prompt', ''), 'points': ['Include: ' + ' and '.join(q['mustInclude'])] if q.get('mustInclude') else [],
        'versions': versions([('guided', paras(s.get('guided'))), ('default', paras(s.get('paragraphs')))])})
    if s.get('good') and s.get('excellent'):
        G['story'][-1]['bands'] = [dict(b, paras=paras(s[k])) for k, b in zip(('guided', 'good', 'excellent'), SBANDS)]

# Reports
G['reports'] = []
for r in load('reports', 'data', 'report-samples.json')['reports']:
    st = r.get('styles', {})
    G['reports'].append({'id': r['id'], 'title': r['title'], 'kind': r.get('type', ''), 'question': r['question'],
        'context': '', 'points': r.get('keyPoints', []),
        'versions': versions([(k, from_html(st[k])) for k in ('guided', 'default', 'professional', 'formal') if k in st])})

for k in G:
    G[k] = [x for x in G[k] if x['versions']]
d = os.path.join(ROOT, 'data', 'writing', 'samples')
os.makedirs(d, exist_ok=True)
for k, v in G.items():   # one file a task, so a phone loads only the task it opened
    with open(os.path.join(d, k + '.json'), 'w', encoding='utf-8') as f:
        json.dump({'meta': {'note': 'Built by tools/build-samples-gallery.py from the task\'s samples and questions files; do not edit by hand.'}, 'texts': v}, f, ensure_ascii=False, separators=(',', ':'))
    print(k, len(v), 'texts', os.path.getsize(os.path.join(d, k + '.json')) // 1024, 'KB')
