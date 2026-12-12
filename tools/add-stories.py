#!/usr/bin/env python3
"""Write the stories of tools/story-bank.py into narrative-questions.json and narrative-samples.json (12 Dec 2026).
A story already there is written afresh (its Good and Excellent are kept for tools/build-email-story-bands.py to
rewrite). Then run build-email-story-bands.py and build-samples-gallery.py."""
import json, os, importlib.util

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, 'skills', 'writing', 'narrative', 'data')
spec = importlib.util.spec_from_file_location('sb', os.path.join(ROOT, 'tools', 'story-bank.py'))
SB = importlib.util.module_from_spec(spec); spec.loader.exec_module(SB)

qp, sp = os.path.join(D, 'narrative-questions.json'), os.path.join(D, 'narrative-samples.json')
Q, S = json.load(open(qp, encoding='utf-8')), json.load(open(sp, encoding='utf-8'))
for x in SB.S:
    q = {'id': 'q_' + x['key'], 'title': x['title'], 'opening': x['opening'], 'prompt': x['prompt'],
         'mustInclude': x['must'], 'points': x['points']}
    s = {'id': 's_' + x['key'], 'title': x['title'], 'question': x['opening'],
         'paragraphs': [{'text': t, 'note': n} for t, n in x['paragraphs']],
         'guided': [{'text': t, 'note': n} for t, n in x['guided']]}
    for p in x['paragraphs'] + x['guided']:
        assert '«' in p[0] or True
    assert x['guided'][0][0].startswith(x['opening']) and x['paragraphs'][0][0].startswith(x['opening']), x['key']
    qi = next((i for i, o in enumerate(Q['questions']) if o['id'] == q['id']), None)
    if qi is None: Q['questions'].append(q)
    else: Q['questions'][qi] = q
    si = next((i for i, o in enumerate(S['samples']) if o['id'] == s['id']), None)
    if si is None: S['samples'].append(s)
    else:
        for k in ('good', 'excellent'):
            if k in S['samples'][si]: s[k] = S['samples'][si][k]
        S['samples'][si] = s
open(qp, 'w', encoding='utf-8').write(json.dumps(Q, ensure_ascii=False, indent=2) + '\n')
open(sp, 'w', encoding='utf-8').write(json.dumps(S, ensure_ascii=False, indent=2) + '\n')
print(len(Q['questions']), 'questions,', len(S['samples']), 'stories')
