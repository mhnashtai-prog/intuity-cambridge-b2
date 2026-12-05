#!/usr/bin/env python3
"""Answer A in every Writing game (owner, 5 Dec 2026).

"Isn't the point of each paragraph to follow the pattern used in our samples …
The answer A was created for that purpose. So if all the games can retrieve
these sentences, it will be a pedagogical masterpiece: repetition."

Answer A is each question's Guided answer in the Samples gallery
(data/writing/samples/<task>.json, the version labelled "Guided"): every body
paragraph is built from the task's formula (Firstly, there is no doubt that …
This is because … For example …). This script puts those sentences into the
games that used other model texts:

  1. Each task's Challenge 1 (data/challenge/ultimate-writing-<task>.json) and
     the Mixed challenge (ultimate-writing-all.json). Round ids and prompts' shape
     stay, so the Ring's progress keeps its keys; the hand-picked Which task?
     rounds (data/writing/which-task.json) stay.
     · Rebuild the paragraph: Answer A, so the pupil rebuilds the pattern he
       studied. Linkers on show in a task's Challenge 1 (the pattern is the point);
       hidden in the Mixed challenge, the harder one, wherever the paragraph has
       linkers to hide (they come back, lit, when it is solved).
     · Where does it belong?, Sort, Odd one out, Which task? match: Answers B–D
       (5 Dec 2026, a check after the first run: Answer A's openings repeat by
       design, 26 of the essays' sorting sentences began "Few people would deny",
       so a pupil could answer from three words without reading). Recognising the
       same job in other words is the transfer; no two sentences of one round
       start with the same three words.
  2. The Essay Board (data/challenge/challenge-writing-essay.json): its
     "Build the paragraph." rounds are Answer A body paragraphs.
  3. The staged games, Sequence, Storyboard and Puzzle
     (skills/writing/games/data/<task>-models.json): the Answer A texts come
     first, marked "guided", and the page plays them (the older models stay in
     the file, after them).

Run it again whenever the Samples gallery's data changes:  python3 tools/guided-into-games.py
"""
import json
import os
import random
import re

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..') + '/'
TASKFILE = {'essay': 'essays', 'email': 'emails', 'article': 'articles', 'review': 'reviews', 'report': 'reports', 'story': 'story'}
TASK = {'essay': 'Essay', 'email': 'Email', 'article': 'Article', 'review': 'Review', 'report': 'Report', 'story': 'Story'}
PART_OF = {'introduction': 'intro', 'opening': 'intro', 'beginning': 'intro', 'body paragraph': 'body', 'development': 'body',
           'features': 'body', 'main part': 'body', 'middle': 'body', 'findings': 'body', 'conclusion': 'concl', 'closing': 'concl',
           'recommendation': 'concl', 'ending': 'concl'}


def clean(t):
    return re.sub(r'\s+', ' ', t.replace('«', '').replace('»', '')).strip()


def split(t):
    return [x.strip() for x in re.split(r'(?<=[.!?])\s+(?=[A-Z“"‘\'])', clean(t)) if x.strip()]


# ── Answer A, paragraph by paragraph ──
GUIDED = []   # {task, part, sents, text, head, title, i, n}
TEXTS = {}    # task -> [ {title, paras:[(head, text)]} ]
for t, f in TASKFILE.items():
    d = json.load(open(ROOT + f'data/writing/samples/{f}.json', encoding='utf-8'))
    for x in d['texts']:
        for v in x['versions']:
            if v['label'] != 'Guided':
                continue
            ps = [(p[0], p[1]) for p in v['paras'] if p and p[1]]
            TEXTS.setdefault(t, []).append({'title': x.get('title') or x['id'], 'paras': ps})
            n = len(ps)
            for i, (h, txt) in enumerate(ps):
                hl = (h or '').strip().lower()
                part = 'intro' if (i == 0 or hl == 'introduction') else 'concl' if (i == n - 1 or hl == 'conclusion') else 'body'
                GUIDED.append({'task': t, 'part': part, 'sents': split(txt), 'text': clean(txt), 'head': h, 'title': x.get('title'), 'i': i, 'n': n})


# Answers B–D (every version but the Guided one), for the rounds that ask him to recognise
OTHER = []
for t, f in TASKFILE.items():
    d = json.load(open(ROOT + f'data/writing/samples/{f}.json', encoding='utf-8'))
    for x in d['texts']:
        for v in x['versions']:
            if v['label'] == 'Guided':
                continue
            ps = [(p[0], p[1]) for p in v['paras'] if p and p[1]]
            n = len(ps)
            for i, (h, txt) in enumerate(ps):
                hl = (h or '').strip().lower()
                part = 'intro' if (i == 0 or hl == 'introduction') else 'concl' if (i == n - 1 or hl == 'conclusion') else 'body'
                OTHER.append({'task': t, 'part': part, 'sents': split(txt), 'text': clean(txt), 'head': h, 'title': (x.get('title') or '') + ' / ' + v['label'], 'i': i, 'n': n})


def opening(s):
    return ' '.join(re.sub(r'[^\w\s\']', '', s).lower().split()[:3])


def okS(s):
    return 35 <= len(s) <= 230 and not re.match(r'^(Dear|Hi|Hey|Yours|Love|Best|Cheers|Take care)\b', s)


def lead(p):
    return next((s for s in p['sents'] if okS(s)), None)


# the same limits as tools/build-writing-ultimate.py: no order round where the paragraph's order is not the only sensible one
NOORDER = {('essay', 'intro'), ('essay', 'concl'), ('report', 'body'), ('story', 'intro')}


def okOrder(p):
    return 3 <= len(p['sents']) <= 5 and all(len(s) <= 260 for s in p['sents']) and (p['task'], p['part']) not in NOORDER


class Pool:
    """Answer A paragraphs (or their lead sentences), dealt in a fixed shuffled order, round-robin across texts."""
    def __init__(self, items, seed):
        R = random.Random(seed)
        by = {}
        for p in items:
            by.setdefault((p['task'], p['title']), []).append(p)
        for v in by.values():
            R.shuffle(v)
        keys = list(by)
        R.shuffle(keys)
        self.items = []
        while any(by.values()):
            for k in keys:
                if by[k]:
                    self.items.append(by[k].pop())
        self.k = 0

    def take(self, avoid=(), openings=()):
        """the next one not in avoid and whose lead sentence does not open like one already in the round"""
        if not self.items:
            return None
        for _ in range(len(self.items)):
            p = self.items[self.k % len(self.items)]
            self.k += 1
            if p not in avoid and not (openings and lead(p) and opening(lead(p)) in openings):
                return p
        for _ in range(len(self.items)):   # a small pool: allow the opening, never the same paragraph
            p = self.items[self.k % len(self.items)]
            self.k += 1
            if p not in avoid:
                return p
        return self.items[(self.k - 1) % len(self.items)]


def guided(task=None, part=None, order=False, needs_lead=False, src=None):
    out = [p for p in (src if src is not None else GUIDED) if (task is None or p['task'] == task) and (part is None or p['part'] == part)]
    if order:
        out = [p for p in out if okOrder(p)]
    if needs_lead:
        out = [p for p in out if lead(p)]
    return out


def part_from(text):
    """'Essay · body paragraph' or 'Rebuild the review’s introduction.' → intro | body | concl"""
    t = (text or '').lower()
    for k, v in sorted(PART_OF.items(), key=lambda kv: -len(kv[0])):
        if k in t:
            return v
    return None


def task_from(text):
    t = (text or '').lower()
    for k in TASK:
        if re.search(r'\b' + k, t):
            return k
    return None


LINKED = re.compile(r'^(This is because|This happens because|For example|For instance|As a result|Consequently|Therefore)\b')
# the linkers the order game hides (data/challenge/games/order.js, LK)
LK = re.compile(r'^(This is because|This happens because|The reason (?:for this )?is that|For example,|For instance,|To illustrate,|In particular,|As a result,|Consequently,|Therefore,|Thus,|Hence,|As a consequence,|On the other hand,|However,|Nevertheless,|In addition,|Moreover,|Furthermore,|What is more,|Besides,|Similarly,|Likewise,|In other words,|To sum up,|In conclusion,|Overall,)')


def recog(task=None, part=None):
    return guided(task, part, needs_lead=True, src=OTHER)


# ── 1. the Mixed challenge ──
def ultimate(fname, only):
    path = ROOT + 'data/challenge/' + fname
    d = json.load(open(path, encoding='utf-8'))
    seed = 20261205
    pools = {}

    def pool(key, items):
        if key not in pools:
            pools[key] = Pool(items, seed + len(pools))
        return pools[key]

    changed = 0
    for r in d['rounds']:
        g, rid = r['game'], r['id']
        if g == 'order' and r.get('unit') == 'sentences':
            t = only or task_from(r.get('tag')) or task_from(r.get('prompt'))
            part = part_from(r.get('tag')) or part_from(r.get('prompt'))
            if not t or not part:
                continue
            p = pool(('o', t, part), guided(t, part, order=True)).take()
            if not p:
                continue
            r['words'] = p['sents']
            # linkers on show in a task's Challenge 1; hidden in the Mixed challenge where there are any to hide
            if only is None and any(LK.match(s) for s in p['sents'][1:]):
                r['hide'] = True
            else:
                r.pop('hide', None)
            r['note'] = re.sub(r'^From a model (\w+)\.', r'From Answer A, the guided \1.', r.get('note', ''))
            changed += 1
        elif g == 'choose' and '-where-' in rid:
            t = only or task_from(r.get('tag'))
            part = part_from(r.get('tag'))
            p = pool(('l', t, part), recog(t, part)).take()
            if not p:
                continue
            r['prompt'] = re.sub(r'“.*”$', '“' + lead(p) + '”', r['prompt'])
            changed += 1
        elif g == 'sort':
            parts = ['intro', 'body', 'concl'] if len(r['bins']) == 3 else ['intro', 'concl']
            used, ops = [], set()
            for it in r['items']:
                part = parts[it[1]]
                p = pool(('l', only, part), recog(only, part)).take(used, ops)
                if p:
                    used.append(p)
                    ops.add(opening(lead(p)))
                    it[0] = lead(p)
            changed += 1
        elif g == 'odd':
            three, one = ('concl', 'intro') if r['prompt'].startswith('Three come from a conclusion') else ('intro', 'concl')
            opts, ops = [], set()
            for _ in range(3):
                p = pool(('l', only, three), recog(only, three)).take(opts, ops)
                opts.append(p)
                if p:
                    ops.add(opening(lead(p)))
            bad = pool(('l', only, one), recog(only, one)).take((), ops)
            if None in opts or not bad:
                continue
            good = [lead(p) for p in opts]
            k = [x for x in r['options']].index(r['answer']) if r['answer'] in r['options'] else 3
            good.insert(k, lead(bad))
            r['options'], r['answer'] = good, lead(bad)
            changed += 1
        elif g == 'match' and r.get('tag') == 'Which task?':
            for pr in r['pairs']:
                t = next((k for k, v in TASK.items() if v == pr[1]), None)
                part = 'intro' if pools.setdefault(('flip', t), [0])[0] % 2 == 0 else 'concl'
                pools[('flip', t)][0] += 1
                p = pool(('l', t, part), recog(t, part)).take()
                if p:
                    pr[0] = lead(p)
            changed += 1
    d['about'] = re.sub(r'from the model \w+s?|from the model texts|from Answer A, the guided answers',
                        'from the Samples gallery: paragraphs to rebuild from Answer A, sentences to recognise from Answers B–D', d.get('about', ''))
    json.dump(d, open(path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    return changed


# ── 2. the Essay Board's paragraphs ──
def essay_board():
    path = ROOT + 'data/challenge/challenge-writing-essay.json'
    d = json.load(open(path, encoding='utf-8'))
    pl = Pool([p for p in guided('essay', 'body', order=True) if LINKED.match(p['sents'][1])], 20261205)
    n = 0
    for r in d['rounds']:
        if r['game'] == 'order' and r.get('unit') == 'sentences' and r['id'].startswith('we-order-'):
            p = pl.take()
            r['words'] = p['sents']
            r['note'] = 'Answer A’s pattern: topic sentence → reason (This is because …) → example (For example …). From “' + (p['title'] or '') + '”.'
            n += 1
    d['source'] = re.sub(r'paragraphs from the 25 sample essays \([^)]*\)', 'paragraphs from Answer A, the guided essays (data/writing/samples/essays.json)', d.get('source', ''))
    json.dump(d, open(path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    return n


# ── 3. the staged games' texts ──
def staged():
    out = {}
    for t, f in (('essay', 'essays'), ('report', 'reports'), ('review', 'reviews'), ('email', 'emails')):
        path = ROOT + f'skills/writing/games/data/{f}-models.json'
        d = json.load(open(path, encoding='utf-8'))
        old = [s for s in d['samples'] if not s.get('guided')]
        new = []
        for tx in TEXTS[t]:
            ps, n = tx['paras'], len(tx['paras'])
            paras = []
            for i, (h, txt) in enumerate(ps):
                if t == 'report':
                    lab = h or ('Introduction' if i == 0 else 'Conclusion' if i == n - 1 else f'Section {i}')
                elif t == 'email':
                    lab = 'Opening' if i == 0 else 'Closing' if i == n - 1 else ('Main Content' if n == 3 else f'Main Content {i}')
                else:
                    lab = 'Introduction' if i == 0 else ('Recommendation' if t == 'review' else 'Conclusion') if i == n - 1 else f'Body Paragraph {i}'
                paras.append({'label': lab, 'text': clean(txt)})
            new.append({'topic': tx['title'], 'guided': True, 'paragraphs': paras})
        d['samples'] = new + old
        d['guided'] = 'The first ' + str(len(new)) + ' texts are Answer A, the guided answers of the Samples gallery (tools/guided-into-games.py); the page plays those.'
        with open(path, 'w', encoding='utf-8') as fh:   # these files are kept at indent 2
            json.dump(d, fh, ensure_ascii=False, indent=2)
            fh.write('\n')
        out[f] = (len(new), len(old))
    return out


if __name__ == '__main__':
    for t in TASK:
        print('Mixed challenge', t, ultimate(f'ultimate-writing-{t}.json', t), 'rounds')
    print('Mixed challenge all', ultimate('ultimate-writing-all.json', None), 'rounds')
    print('Essay Board', essay_board(), 'paragraph rounds')
    print('Staged games', staged())
