#!/usr/bin/env python3
"""Challenge 1 · Skills, for essays (owner, 5 Dec 2026: "please go ahead with Challenge 1").

Writes data/challenge/skills-writing-essay.json. challenge.html (board=1, the Challenge) plays a
topic's skills-<topic>.json before its Ultimate rounds; ?old=1 plays the Ultimate as before.

Fourteen tiles, in the order of the track (`deck`), each its own exercise in its own interface,
none repeated: reading the task first, then the paragraph, then the sentence, then writing.
Answer A (Guided) is what a pupil rebuilds; Answers B–D are what he recognises (CLAUDE.md,
5 Dec 2026). At least twelve rounds an exercise, so the Challenge's memory (fresh first) has room.

Run again when the samples change:  python3 tools/build-skills-board.py
"""
import json, random, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
random.seed(20261205)
S = lambda t: json.loads((ROOT / f'data/writing/samples/{t}.json').read_text())['texts']
ESS = S('essays')
SPLIT = re.compile(r'(?<=[.!?])\s+(?=[«A-Z"“‘])')
clean = lambda s: re.sub(r'\s+', ' ', s.replace('«', '').replace('»', '')).strip()
sents = lambda p: [clean(x) for x in SPLIT.split(p.strip()) if clean(x)]
words = lambda s: len(s.split())
head3 = lambda s: ' '.join(re.sub(r'[^\w\s\']', '', s.lower()).split()[:3])

def paras(v): return [p[1] for p in v['paras'] if p and p[1]]
def guided(t): return next(v for v in t['versions'] if v.get('label') == 'Guided')
def others(t): return [v for v in t['versions'] if v.get('label') != 'Guided']
def distinct3(xs): return len({head3(x) for x in xs}) == len(xs)

SHORT = {'technology and communication': 'communication', 'job satisfaction and mental health': 'job satisfaction',
    'saving energy and water': 'saving energy', 'long-distance relationships': 'long-distance friends',
    'trying products before buying': 'trying products on', 'sponsorship and endorsements': 'sponsorship deals',
    'artificial intelligence and health': 'AI and health', 'financial considerations': 'money',
    'cooking lessons for every pupil': 'cooking lessons', 'improvements in battery technology': 'better batteries',
    'how much time is spent at work': 'time at work', 'the type of work which is done': 'the type of work',
    'the kind of animals in danger': 'which animals', 'reasons for protecting them': 'why protect them',
    'who you enjoy yourself with': 'having fun', 'who will help you when you have problems': 'help with problems',
    'online vs face-to-face communication': 'online or face to face', 'impact on local businesses': 'local shops',
    'the entertainment they provide': 'entertainment', 'importance of friends and family': 'friends and family',
    'they can be entertaining and fun': 'they are fun', 'they encourage unnecessary spending': 'needless spending',
    'communication and connection': 'communication', 'companionship and reducing loneliness': 'company',
    'responsibility and costs': 'responsibility', 'keeping people informed': 'information',
    'competition between companies': 'competition', 'appearance pressure': 'looks',
    # 12 Dec 2026: the five teenage essays and the four questions in our own words
    'concentrating in lessons': 'concentration', 'spending breaktime with friends': 'breaktime with friends',
    'saving time in the morning': 'saving time', 'practising what you learn in class': 'practising in class',
    'time for hobbies and rest': 'hobbies and rest', 'learning to be responsible': 'responsibility',
    'which animals are at risk': 'which animals', 'why protecting them matters': 'why protect them',
    'cars, planes and other transport': 'transport', 'dirty rivers and oceans': 'rivers and oceans',
    'how much looks really matter': 'how much looks matter'}
def note(p):
    p = re.sub(r'\s*\(your own idea\)', '', p).strip()
    return SHORT.get(p, p)
def notes(t): return [note(p) for p in t['points']]
def question(t): return t['question'].strip()
STOP = set("the a an and or but of to in on for with is are was be it this that these those they we our their its as at by from can will would more most many much very also than which who what when there have has not no so such into about".split())
def bag(p): return {w for w in re.findall(r"[a-z']{4,}", clean(p).lower()) if w not in STOP}
def noted(t, v):
    """B–D do not always take the notes in order: name each body paragraph by the note whose Answer A
    paragraph it shares most words with, and only when the match is clear (else None)"""
    A = [bag(p) for p in paras(guided(t))[1:-1]]
    out = []
    for p in paras(v)[1:-1]:
        b = bag(p); sc = sorted(((len(b & a), i) for i, a in enumerate(A)), reverse=True)
        out.append(sc[0][1] if len(sc) > 1 and sc[0][0] >= 3 and sc[0][0] >= sc[1][0] + 2 else None)
    return out if len(A) == 3 else []
def leans(t, s, x, others_):
    """a sentence leans to note x: it shares more words with Answer A's paragraph for x than with any other"""
    A = [bag(p) for p in paras(guided(t))[1:-1]]; b = bag(s)
    return all(len(b & A[x]) > len(b & A[y]) for y in others_)
def core(p, n=9):
    """what a paragraph is about: a topic sentence carries its point at the end, after its fixed phrase,
    so a long one keeps its last n words"""
    w = sents(p)[0].rstrip('.').split()
    return ' '.join(w) if len(w) <= n + 2 else '…' + ' '.join(w[-n:])
def lead(p, n=6):
    """what a paragraph is about: its first sentence without the marked opening phrase («…»)"""
    raw = SPLIT.split(p.strip())[0]
    core = re.sub(r'«[^»]*»', ' ', raw)
    w = re.sub(r'\s+', ' ', core).strip(' ,.').split()
    if len(w) < 2: w = clean(raw).split()
    out = ' '.join(w[:n]).rstrip(',.;')
    return out[0].upper() + out[1:] + ('…' if len(w) > n else '')

# play = the interface (the tile's game), game = the round's data format (what its renderer reads)
GAME_OF = {'match': 'match', 'swipe': 'either', 'choose': 'choose', 'pendulum': 'pendulum', 'defuse': 'choose', 'evidence': 'evidence',
           'sortgame': 'sort', 'pegs': 'match', 'knockout': 'odd', 'refer': 'refer', 'order': 'order', 'forge': 'order', 'pairs': 'gap', 'hunt': 'correct', 'notes': 'notes'}
rounds, deck = [], []
def add(play, title, ask, r, key):
    n = sum(1 for x in rounds if x['_k'] == key) + 1
    g = r.pop('game', GAME_OF[play])
    rounds.append(dict(play=play, game=g, title=title, ask=ask, id='gse-%s-%02d' % (key, n), _k=key, **r))

# ── 01 · Which task? (Match) · four openings, four tasks; Answers B–D ─────────
OPEN = {}
for task, name in [('essays', 'Essay'), ('articles', 'Article'), ('reviews', 'Review'), ('reports', 'Report')]:
    OPEN[name] = []
    for t in S(task):
        for v in others(t):
            ps = paras(v)
            if ps:
                s = sents(ps[0])[0]
                if 6 <= words(s) <= 11 and not s.lower().startswith(('dear', 'to:', 'subject', 'title')): OPEN[name].append(s)
    random.shuffle(OPEN[name])
for k in range(14):
    names = random.sample(list(OPEN), 3)
    pick = [(OPEN[n][k % len(OPEN[n])], n) for n in names]
    if not distinct3([p[0] for p in pick]): continue
    add('match', 'Which task?', 'Each line opens a different task. Match each opening to its task.',
        {'prompt': 'Match each opening to its task.', 'pairs': [[a, b] for a, b in pick], 'tag': 'the task',
         'note': 'An essay opens on the topic and its aim; an article talks to the reader; a review names what it reviews; a report states its purpose.'}, 'task')
deck.append('match')

# ── 02 · Does it answer the question? (Swipe) · topic sentences B–D against tempting off-point lines ─
OFF = {
    'life-better-today': ['My grandfather was born in a small village near the sea.', 'Video games are very popular with teenagers today.'],
    'work-money-enjoyment': ['My uncle works in a bank in Lisbon.', 'Many jobs today can be done from a laptop.'],
    'endangered-animals': ['Pandas live in the mountains of central China.', 'Many people keep cats and dogs as pets.'],
    'friends-vs-family': ['I met my best friend at primary school.', 'Families are much smaller today than in the past.'],
    'environment-pollution': ['Pollution is a word we hear on the news every day.', 'My town has a beautiful river with old bridges.'],
    'fashion-industry': ['My favourite shop sells jeans and trainers.', 'Fashion shows take place in Paris and Milan every year.'],
    'learning-languages': ['English is spoken in many countries around the world.', 'I started learning French when I was nine.'],
    'technology-social-interaction': ['The first mobile phones were very large and heavy.', 'My sister has over five hundred photos on her phone.'],
    'online-shopping': ['Amazon was founded in 1994.', 'Shopping centres are often crowded at weekends.'],
    'sports-money': ['Football is the most popular sport in Portugal.', 'Cristiano Ronaldo was born in Madeira in 1985.'],
    'school-sports': ['Our school has a gym and two football pitches.', 'Basketball was invented in the United States.'],
    'social-media-addiction': ['Instagram was launched in 2010.', 'Many teenagers have a phone by the age of twelve.'],
    'work-from-home': ['Most offices open at nine in the morning.', 'My mother has a desk in the living room.'],
    'electric-cars': ['The first cars were built over a hundred years ago.', 'My neighbour has a red car.'],
    'online-learning': ['Many schools now use tablets in class.', 'Schools closed for months in 2020.'],
    'pets-wellbeing': ['My cat is called Mimi and she is three years old.', 'Dogs come in hundreds of different breeds.'],
}
for t in ESS:
    if t['id'] not in OFF: continue
    good = []
    for v in others(t):
        for p in paras(v)[1:-1]:
            s = sents(p)[0]
            if 7 <= words(s) <= 22: good.append(s)
    random.shuffle(good)
    if len(good) < 2: continue
    cards = [{'t': g, 'side': 1, 'why': 'It answers the question: it gives a reason for a view.'} for g in good[:2]] + \
            [{'t': o, 'side': 0, 'why': 'True, maybe, but it does not answer the question: it is a fact or a story, not a point.'} for o in OFF[t['id']]]
    random.shuffle(cards)
    add('swipe', 'Does it answer the question?', 'The question: ' + question(t) + ' Swipe each sentence to its side.',
        {'game': 'either', 'left': 'Off the point', 'right': 'Answers it', 'cards': cards, 'tag': 'answering the question',
         'note': 'Every sentence in a body paragraph helps answer the question. A fact or a story only counts when it backs up a point.'}, 'answers')
deck.append('swipe')

# ── 03 · Which note is missing? (Choose) · two body openers of B–D, three notes ──
for t in ESS:
    ns = notes(t)
    for v in [guided(t)]:   # Answer A takes the notes in order; B–D do not always
        body = paras(v)[1:-1]
        if len(body) != 3: continue
        miss = random.randrange(3)
        shown = [core(body[i], 10) for i in range(3) if i != miss]
        cut = lambda s: s
        add('choose', 'Which note is missing?', 'An essay must cover both notes and your own idea. Which one has this writer left out?',
            {'prompt': question(t) + '\nParagraph: ' + cut(shown[0]) + '\nParagraph: ' + cut(shown[1]),
             'options': ns, 'answer': ns[miss], 'tag': 'covering the notes',
             'note': 'Leaving a note out costs marks for Content, however good the rest is.'}, 'missing')
deck.append('choose')

# ── 04 · Your own idea (The notes) · the idea for the third paragraph ─────────
# 7 Dec 2026 (owner: "the screen gives them a question with two ideas and then a choice of three ideas … the one
# closest to the question"; the four pendulums before it were "incomprehensible"): the exam paper with 1. and 2.
# printed and 3. left for the pupil, and three ideas under it. The two that are not right are written by hand for
# each essay, as the slips B2 writers make: a note said again in other words (R, with the note's number), and an
# idea that does not answer this question (O) or a story instead of a point (S).
PERSONAL = ['my holidays', 'my best friend', 'my cousin', 'last summer', 'my birthday', 'my favourite film']
pool = [t for t in ESS if all(len(x) <= 22 for x in notes(t))]
OWN = {'life-better-today': ('better medicine', 1, 'my great-grandmother', 'S'),
       'school-uniform': ('designer clothes', 1, 'my school bag', 'O'),
       'endangered-animals': ('pandas and tigers', 1, 'pets at home', 'O'),
       'friends-vs-family': ('going out together', 1, "my cousin's party", 'S'),
       'environment-pollution': ('cars and buses', 1, 'weather forecasts', 'O'),
       'protect-environment': ('recycling bins', 1, 'the climate long ago', 'O'),
       'fashion-industry': ('expensive brands', 2, 'my new trainers', 'S'),
       'learning-languages': ('having fun', 1, 'exam grades', 'O'),
       'learning-history': ('past mistakes', 1, 'maths lessons', 'O'),
       'technology-social-interaction': ('Instagram and TikTok', 2, 'my new phone', 'S'),
       'online-shopping': ('shopping from home', 1, 'online banking', 'O'),
       'phones-school': ('paying attention', 1, 'my new phone', 'S'),
       'city-countryside': ('cinemas and clubs', 1, 'my holiday in Paris', 'S'),
       'advertising-society': ('useful information', 1, 'TV programmes', 'O'),
       'helping-others': ('helping your parents', 1, 'my cousin', 'S'),
       'school-sports': ('working together', 1, "sports stars' pay", 'O'),
       'advertising-children': ('wasting money', 2, 'my little brother', 'S'),
       'family-size': ('the money it costs', 1, 'my best friend', 'S'),
       'technology-future': ('video calls', 1, 'old computers', 'O'),
       'part-time-jobs': ('pocket money', 1, 'famous millionaires', 'O'),
       'childhood-obesity': ('school lunches', 1, 'my favourite snack', 'S'),
       'social-media-addiction': ('online friends', 1, 'mobile phone prices', 'O'),
       'homework': ('revising at home', 1, 'school buildings', 'O'),
       'electric-cars': ('cheaper fuel', 2, 'car colours', 'O'),
       'online-learning': ('studying any time', 1, 'school buildings', 'O'),
       'pets-wellbeing': ('vet bills', 2, 'my dog Max', 'S')}
WHY = {'O': '«%s» does not answer this question', 'S': '«%s» is a story, not a point'}
for t in ESS:
    ns = notes(t)
    if len(ns[2]) > 22 or len(ns[0]) > 22: continue
    random.choice([x for x in pool if x['id'] != t['id']]); random.choice(PERSONAL)   # the old draws stay, so the rest of the board is unchanged
    if t['id'] not in OWN: continue
    rep, k, off, kind = OWN[t['id']]
    add('notes', 'Your own idea', 'Which idea would you write about in your third paragraph? Tap it.',
        {'game': 'notes', 'question': question(t), 'notes': [ns[0], ns[1]], 'options': [ns[2], rep, off], 'answer': ns[2], 'tag': 'planning',
         'note': '«%s» is new and answers the question. «%s» says note %d again in other words, and %s.'
                 % (ns[2], rep, k, WHY[kind] % off)}, 'ownidea')
deck.append('notes')

# ── 05 · Say the question another way (Defuse) · the opening sentence ─────────
for t in ESS:
    for v in others(t)[:1]:
        ps = paras(v)
        right = sents(ps[0])[0]
        jump = sents(ps[1])[0]
        other = random.choice([x for x in ESS if x['id'] != t['id']])
        far = sents(paras(others(other)[0])[0])[0]
        copy = re.sub(r"^['‘]|['’]$", '', question(t).split("' ")[0].split('’ ')[0]).strip()
        copy = re.sub(r"['’]\s*(Do you agree\?|What do you think\?)$", '', copy).strip().rstrip("'’")
        if not copy.endswith(('.', '?')): copy += '.'
        opts = [right, copy, jump, far]
        if len(set(opts)) < 4 or any(words(o) > 30 for o in opts): continue
        add('defuse', 'Say the question another way', 'Which is the best first sentence? It brings in the topic in its own words. Cut its wire before the fuse burns out.',
            {'game': 'choose', 'prompt': question(t), 'options': opts, 'answer': right, 'tag': 'the opening',
             'note': 'A good first sentence brings in the topic in new words. Copying the question, starting on a point, or a topic from another question all lose the reader.'}, 'opening')
deck.append('defuse')

# ── 06 · Find the writer's view (evidence) · B–D openings and endings ─────────
VIEW = re.compile(r"\bI (firmly |strongly |truly |personally |would |do )?(believe|think|feel|argue|am convinced|agree|disagree|would argue)\b|In my (view|opinion)|my (own )?(personal )?(view|opinion)\b|point of view|As far as I am concerned|it seems to me|I am (firmly )?convinced", re.I)
AIM = re.compile(r"(present|explain|give|set out|share|outline|discuss) (my|our) (own )?(personal )?views?|this essay will|in this essay I will (discuss|look|consider|examine)", re.I)
for t in ESS:
    for v in others(t):
        for p in (paras(v)[0], paras(v)[-1]):
            ss = sents(p)
            hit = [i for i, s in enumerate(ss) if VIEW.search(s) and not AIM.search(s)]
            if any(AIM.search(s) and not VIEW.search(AIM.sub('', s)) for s in ss) and len(hit) != 1: continue
            if 3 <= len(ss) <= 4 and len(hit) == 1 and all(words(s) <= 30 for s in ss):
                add('evidence', "Find the writer's view", 'Tap the sentence where the writer says what they think.',
                    {'prompt': 'Tap the sentence where the writer says what they think.', 'sentences': ss, 'answer': hit[0], 'tag': 'giving your opinion',
                     'note': 'Cambridge asks for your opinion. Say it once, clearly, in the opening, and again in the ending.'}, 'view')
deck.append('evidence')

# ── 07 · Which paragraph? (Sort) · supporting sentences of B–D into their notes ──
for t in ESS:
    ns = notes(t); made = 0
    for v in others(t):
        nt = noted(t, v); B = paras(v)[1:-1]
        ix = {n: i for i, n in enumerate(nt) if n is not None}
        for x, y in [(0, 1), (1, 2), (0, 2)]:
            if made >= 2 or x not in ix or y not in ix: continue
            a = [s for s in sents(B[ix[x]])[1:] if words(s) <= 22 and leans(t, s, x, [y])][:3]
            b = [s for s in sents(B[ix[y]])[1:] if words(s) <= 22 and leans(t, s, y, [x])][:3]
            if len(a) < 2 or len(b) < 2 or not distinct3(a + b): continue
            items = [[s, 0] for s in a] + [[s, 1] for s in b]; random.shuffle(items); made += 1
            add('sortgame', 'Which paragraph?', 'Each sentence backs up one of two notes. Send it to its paragraph before the ring burns out.',
                {'game': 'sort', 'prompt': question(t), 'bins': [ns[x], ns[y]], 'items': items, 'tag': 'one point a paragraph',
                 'note': 'A paragraph keeps to one point. A sentence about the other note belongs in its own paragraph.'}, 'paragraph')
            break
deck.append('sortgame')

# ── 08 · Back it up (Pegs) · each point to the example that supports it ────────
EX = re.compile(r'^(For example|For instance|To illustrate|As an example|A good example|An example)', re.I)
EXIN = re.compile(r'\b(for example|for instance|such as|to illustrate|a good example|like when)\b', re.I)
for t in ESS:
    ns = notes(t); made = 0
    for v in others(t):
        if made >= 2: break
        nt = noted(t, v)
        if sorted(x for x in nt if x is not None) != [0, 1, 2]: continue
        body = [paras(v)[1:-1][nt.index(i)] for i in range(3)]
        def support(i):
            c = [s for s in sents(body[i])[1:] if words(s) <= 24 and leans(t, s, i, [j for j in range(3) if j != i])]
            c.sort(key=lambda s: 0 if (EX.match(s) or EXIN.search(s)) else 1)
            return c[0] if c else None
        exs = [support(i) for i in range(3)]
        if all(exs) and distinct3(exs):
            add('pegs', 'Back it up', 'Each point needs a sentence that backs it up: a reason or an example. Pick up a peg, then tap the point it backs up.',
                {'game': 'match', 'prompt': question(t), 'pairs': [[ns[i], exs[i]] for i in range(3)], 'tag': 'supporting a point',
                 'note': 'A reason or an example only helps when it backs up the point of its own paragraph.'}, 'backup')
            made += 1
deck.append('pegs')

# ── 09 · Cut the sentence (Knock-out) · three from one paragraph, one from another ─
for t in ESS:
    ns = notes(t)
    for v in others(t):
        nt = noted(t, v); B = paras(v)[1:-1]
        ix = {n: i for i, n in enumerate(nt) if n is not None}
        if 0 not in ix or 1 not in ix: continue
        body = [B[ix[0]], B[ix[1]]]
        keep = [s for s in sents(body[0]) if words(s) <= 24][:3]
        intr = [s for s in sents(body[1])[1:] if words(s) <= 24 and leans(t, s, 1, [0])]
        if len(keep) < 3 or not intr: continue
        bad = random.choice(intr)
        if not distinct3(keep + [bad]): continue
        add('knockout', 'Cut the sentence', 'Three of these sentences make the paragraph about «%s». Knock out the one from another paragraph.' % ns[0],
            {'game': 'odd', 'options': keep + [bad], 'answer': bad, 'tag': 'one point a paragraph',
             'note': 'It is a good sentence, but it backs up «%s»: it belongs in that paragraph.' % ns[1]}, 'cut')
        break
deck.append('knockout')

# ── 10 · What does it point back to? (refer) ────────────────────────────────
REFER = [
    ('{{Many young people}} {{spend several hours a day on social media}}. [[This]] can affect {{their sleep}}.', 1, 'This points back to the whole idea before it: spending hours on social media.'),
    ('{{Electric cars}} are expensive, but {{their batteries}} are getting cheaper. [[They]] will soon cost the same as {{petrol cars}}.', 0, 'They = electric cars: it is the cars that will cost the same as petrol cars.'),
    ('{{Children}} {{must feed and walk their pets every day}}. [[This]] teaches them {{responsibility}}.', 1, 'This points back to the whole idea: feeding and walking a pet every day.'),
    ('{{Online shops}} are open {{day and night}}, so {{customers}} can buy whenever they like. [[They]] do not need to wait for the weekend.', 2, 'They = customers: the people who would otherwise wait for the weekend.'),
    ('{{Some footballers}} earn {{millions of euros}} a year from {{sponsors}}. [[This money]] often comes from advertising.', 1, 'This money = the millions of euros.'),
    ('{{Travelling during a gap year}} can be {{expensive}}, so {{many students}} work first to pay for [[it]].', 0, 'It = travelling during a gap year: that is what they pay for.'),
    ('{{Factories}} pour {{waste}} into {{rivers}}, and [[it]] then reaches the sea.', 1, 'It = waste. Rivers would be "they".'),
    ('{{Learning a language}} opens {{new doors}}. [[It]] also helps us {{understand other cultures}}.', 0, 'It = learning a language.'),
    ('{{Teachers}} say that {{pupils}} who do {{sport}} concentrate better. [[They]] also sleep better at night.', 1, 'They = pupils: the ones who do sport and sleep better.'),
    ('{{Working from home}} saves {{time}}, but {{many people miss their colleagues}}. [[This]] is why some still prefer the office.', 2, 'This = missing their colleagues: that is why some prefer the office.'),
    ('{{Advertisements}} show {{happy families}} with {{new toys}}, so {{children}} believe [[they]] need them too.', 3, 'They = children: the children believe they need the toys.'),
    ('{{Fast food}} is cheap and {{quick}}, but {{many teenagers}} eat [[it]] every day.', 0, 'It = fast food: what they eat every day.'),
    ('{{Big cities}} offer {{more jobs}}, but {{rents}} are high. [[This]] makes it hard for {{young people}} to leave home.', 2, 'This = rents being high: that is what makes it hard to leave home.'),
]
for text, ans, why in REFER:
    add('refer', 'What does it point back to?', 'Tap what the word in bold points back to.',
        {'text': text, 'answer': ans, 'tag': 'referring back', 'note': why}, 'refer')
deck.append('refer')

# ── 11 · Order the essay (Put in order) · Answer A's five paragraph openers ────
for t in ESS:
    ps = paras(guided(t))
    short = lambda s: ' '.join(s.split()[:8]).rstrip(',') + ('…' if words(s) > 8 else '')   # one phone screen
    if len(ps) != 5: continue
    firsts = [short(sents(ps[0])[0])] + [core(p, 8) for p in ps[1:4]] + [short(sents(ps[4])[0])]
    if len(set(firsts)) == 5:
        add('forge', 'Order the essay', 'Notes: %s, %s, then your own idea. Forge the essay: the opening, the notes in order, your own idea, the ending.' % tuple(notes(t)[:2]),
            {'game': 'order', 'prompt': question(t) + ' Notes: ' + ', '.join(notes(t)[:2]) + '; your own idea.', 'words': firsts, 'unit': 'sentences', 'tag': 'the plan',
             'note': 'Opening, Note 1, Note 2, your own idea, ending: the plan every essay here follows.'}, 'essayorder')
deck.append('forge')

# ── 12 · Order the paragraph (Put in order) · an Answer A body paragraph ───────────────
for t in ESS:
    for p in paras(guided(t))[1:-1]:
        ss = sents(p)
        if len(ss) == 3 and all(words(s) <= 20 for s in ss):
            add('order', 'Order the paragraph', 'Put the paragraph in order: the point, then why, then an example or what follows.',
                {'prompt': 'Put the paragraph in order.', 'words': ss, 'unit': 'sentences', 'tag': 'building a paragraph',
                 'note': 'The point first, then why, then an example or what follows.'}, 'paraorder')
            break
deck.append('order')

# ── 13 · Too repetitive (Pairs) · type another word for the third one ───────────
REP = [
    ('Healthcare is important, and education is important too. However, the most ___ (important) thing is family.', ['significant', 'vital', 'essential', 'crucial', 'valuable', 'precious', 'fundamental', 'key', 'meaningful', 'vital']),
    ('Phones are a big problem in schools. They cause a big distraction and a ___ (big) waste of time.', ['huge', 'great', 'enormous', 'massive', 'considerable', 'major', 'real', 'terrible', 'complete', 'total', 'serious', 'large', 'colossal', 'giant']),
    ('Cities have good schools and good hospitals. They also offer ___ (good) jobs.', ['better', 'well-paid', 'excellent', 'great', 'decent', 'attractive', 'more', 'well paid', 'rewarding', 'interesting', 'wonderful', 'fantastic', 'high-paying', 'well-paying', 'nice', 'many', 'plenty of']),
    ('Fast food is bad for our health and bad for the planet. It is also a ___ (bad) habit to start young.', ['harmful', 'unhealthy', 'dangerous', 'poor', 'terrible', 'damaging', 'unwise', 'negative', 'risky', 'awful', 'horrible', 'nasty', 'destructive']),
    ('Many students get tired at school. They get bored and ___ (get) stressed before exams.', ['become', 'feel', 'grow', 'end up', 'are', 'can become', 'often feel', 'often become']),
    ('Some people say that uniforms are fair. Others say that they are boring. Experts ___ (say) that they reduce bullying.', ['believe', 'argue', 'claim', 'think', 'suggest', 'report', 'agree', 'insist', 'state', 'maintain', 'point out', 'conclude', 'feel', 'explain', 'stress', 'have found', 'say']),
    ('Sport is very good for us. It is very healthy and ___ (very) popular with teenagers.', ['extremely', 'really', 'hugely', 'incredibly', 'highly', 'enormously', 'particularly', 'remarkably', 'immensely', 'exceptionally', 'widely', 'massively', 'so', 'truly', 'amazingly']),
    ('The first thing is cost. The second thing is time. The last ___ (thing) is comfort.', ['point', 'factor', 'issue', 'reason', 'consideration', 'aspect', 'one', 'concern', 'element', 'question', 'matter']),
    ('Online learning has many advantages. One advantage is flexibility, and another ___ (advantage) is cost.', ['benefit', 'plus', 'strength', 'positive', 'merit', 'pro', 'upside', 'plus point', 'good point', 'positive point', 'bonus', 'asset', 'good thing', 'strong point']),
    ('Pets make people happy. A dog makes its owner happy, and children are ___ (happy) with a cat.', ['delighted', 'cheerful', 'glad', 'content', 'thrilled', 'pleased', 'joyful', 'overjoyed', 'satisfied', 'contented', 'happier', 'over the moon']),
    ('Advertising shows people new products. It shows prices, and it ___ (shows) special offers.', ['presents', 'displays', 'advertises', 'announces', 'highlights', 'promotes', 'features', 'lists', 'mentions', 'includes', 'reveals', 'offers', 'advertizes']),
    ('There are many problems in big cities. Traffic is a problem, and noise is another ___ (problem).', ['issue', 'difficulty', 'challenge', 'concern', 'drawback', 'nuisance', 'obstacle', 'worry', 'downside', 'disadvantage', 'headache']),
]
for prompt, acc in REP:
    w = re.search(r'\(([^)]+)\)', prompt).group(1)
    add('pairs', 'Too repetitive', 'The writer has used «%s» three times. Type another word for the third one.' % w,
        {'game': 'gap', 'prompt': prompt, 'answer': acc, 'tag': 'range of vocabulary',
         'note': 'Examiners reward a range of words. %s would all work.' % ', '.join(acc[:3]).capitalize()}, 'repeat')
deck.append('pairs')

# ── 14 · Fix the reference (Hunt) ──────────────────────────────────────────────
REF = [
    ('Many teenagers have a phone. It helps him to stay in touch with friends.', 'him', ['them'], 'Teenagers is plural: it helps them.'),
    ('Social media connects people. However, they can also make us feel lonely.', 'they', ['it', 'this', 'social media'], 'Social media is one thing here: it can also make us feel lonely.'),
    ('Schools should teach cooking. This skills would help pupils eat better.', 'This skills', ['These skills', 'This skill', 'Such skills', 'these skills', 'this skill'], 'This + one, these + more than one: these skills, or this skill.'),
    ('Tourists bring money to small towns, but it can also cause traffic jams.', 'it', ['they', 'this', 'tourism', 'tourists'], 'Tourists is plural: they can also cause traffic jams.'),
    ('Exercise improves our mood. Furthermore, they keep us healthy.', 'they keep', ['it keeps', 'this keeps', 'exercise keeps', 'it also keeps'], 'Exercise is one thing: it keeps us healthy.'),
    ('Young people should learn a second language. This would help him to find a job.', 'him', ['them'], 'Young people is plural: it would help them.'),
    ('Online shopping saves time. Those is why many people prefer it.', 'Those is', ['That is', 'This is', "That's", 'that is', 'this is'], 'One idea, one word: that is why…'),
    ('Many people work from home now. This means that his journey to work disappears.', 'his', ['their'], 'Many people is plural: their journey.'),
    ('My parents always help me. She is always there when I have a problem.', 'She is', ['They are', 'they are'], 'Parents is plural: they are always there.'),
    ('Electric cars are cleaner than petrol cars, and its batteries are getting cheaper.', 'its', ['their'], 'Cars is plural: their batteries.'),
    ('A pet teaches children responsibility, because they must feed him every day.', 'him', ['it'], 'A pet is it, unless we know it is a he or a she.'),
    ('Advertisements can be fun, but it often encourages children to buy things.', 'it often encourages', ['they often encourage', 'these often encourage', 'ads often encourage', 'advertisements often encourage', 'they also encourage'], 'Advertisements is plural: they often encourage.'),
]
for s, wrong, ans, why in REF:
    add('hunt', 'Fix the reference', 'One word does not match what it points back to. Tap it, then type what should go there.',
        {'game': 'correct', 'sentence': s, 'wrong': wrong, 'answer': ans, 'tag': 'referring back', 'note': why}, 'fixref')
deck.append('hunt')

# ── checks: every exercise has at least twelve rounds; no two openings alike in a round ──
from collections import Counter
c = Counter(r['_k'] for r in rounds)
for k, n in c.items():
    if n < 12: print("THIN", k, n)
for r in rounds: r.pop('_k')
out = {'version': 1, 'section': 'writing', 'topic': 'Essay', 'skills': True,
       'focus': 'Skills: answering the question, one point a paragraph, backing it up, referring back.',
       'note': 'Challenge 1 · Skills for essays: fourteen exercises, one per tile, in the order of the track. Built by tools/build-skills-board.py; do not edit by hand.',
       'deck': deck, 'rounds': rounds}
p = ROOT / 'data/challenge/skills-writing-essay.json'
p.write_text(json.dumps(out, ensure_ascii=False, indent=1) + '\n')
print(p.relative_to(ROOT), len(rounds), dict(c))
