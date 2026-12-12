#!/usr/bin/env python3
"""Write the articles of tools/article-bank.py into article-questions.json, article-samples.json and the question
page's own list (article-question.html QUESTIONS), keeping the two in step (12 Dec 2026). A text already there is
written afresh, its Good and Excellent kept for tools/build-arr-bands.py to rewrite. Then run build-arr-bands.py
and build-samples-gallery.py."""
import json, os, re, importlib.util

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, 'skills', 'writing', 'articles')
spec = importlib.util.spec_from_file_location('ab', os.path.join(ROOT, 'tools', 'article-bank.py'))
AB = importlib.util.module_from_spec(spec); spec.loader.exec_module(AB)

qp, sp = os.path.join(D, 'data', 'article-questions.json'), os.path.join(D, 'data', 'article-samples.json')
Q, S = json.load(open(qp, encoding='utf-8')), json.load(open(sp, encoding='utf-8'))
for a in AB.A:
    q = {'id': a['id'], 'title': a['title'], 'question': a['question'], 'print': AB.PRINT, 'category': a['category'], 'type': a['type']}
    i = next((n for n, o in enumerate(Q['questions']) if o['id'] == a['id']), None)
    if i is None: Q['questions'].append(q)
    else: Q['questions'][i] = q
    rec = {'title': a['title'], 'type': a['type'],
           'guided': [{'label': l, 'sentences': s} for l, s in a['guided']],
           'default': [dict({'label': l, 'sentences': s}, **({'topic': t} if t else {})) for l, s, t in a['default']]}
    old = S.get(a['id'], {})
    for k in ('good', 'excellent'):
        if k in old: rec[k] = old[k]
    S[a['id']] = rec
def ind(p):
    m = re.search(r'\n( +)"', open(p, encoding='utf-8').read(80)); return len(m.group(1)) if m else None
IQ, IS = ind(qp), ind(sp)
open(qp, 'w', encoding='utf-8').write(json.dumps(Q, ensure_ascii=False, indent=IQ) + '\n')
open(sp, 'w', encoding='utf-8').write(json.dumps(S, ensure_ascii=False, indent=IS) + '\n')

# the question page's own list, one line a question, as it was written
hp = os.path.join(D, 'article-question.html'); h = open(hp, encoding='utf-8').read()
js = lambda s: "'" + s.replace('\\', '\\\\').replace("'", "\\'") + "'"
lines = ''.join("  {id:%s,title:%s,question:%s,print:%s,category:%s,type:%s},\n" % tuple(js(x[k]) for k in ('id', 'title', 'question', 'print', 'category', 'type'))
                for x in Q['questions'])
h, n = re.subn(r'(const QUESTIONS=\[\n).*?(\];)', lambda m: m.group(1) + lines + m.group(2), h, count=1, flags=re.S)
assert n == 1
open(hp, 'w', encoding='utf-8').write(h)
print(len(Q['questions']), 'questions,', len([k for k in S if k != 'meta']), 'articles')
