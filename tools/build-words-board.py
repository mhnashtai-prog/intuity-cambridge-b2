#!/usr/bin/env python3
"""Challenge 2 · Words, for essays (owner, 5 Dec 2026: "go ahead").

Writes data/challenge/game-writing-essay.json, the board's own rounds: boardgame.html reads a
topic's game-<topic>.json before its shared Board rounds, so Challenge 1 is untouched and
boardgame.html?...&old=1 still plays the old rounds.

Ten exercises, one per tile, each in its own interface, none repeated:
  either    Either or            Swipe (Revision's tilting deck)   formal or informal, four cards
  odd       Odd one out          Knock-out                         three do one job, one tempting impostor
  match     Match                Pegs                              phrases split inside
  sort      Sort                 Sort                              opening · body · ending
  choose    Multiple choice      Defuse                            the phrase that fits a real sample sentence
  pendulum  Replace the chunk    Swing                             same job, other words
  order     Rebuild              Forge                             a sample sentence from chunks
  gap       Type the linker      Pairs                             typed; any linker of the same job counts
  transform Make it formal       Flip                              key word, as in Use of English Part 4
  correct   Fix it               Hunt                              classic B2 slips

Run again when the samples change:  python3 tools/build-words-board.py
"""
import json, random, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
random.seed(20261205)
TEXTS = json.loads((ROOT / 'data/writing/samples/essays.json').read_text())['texts']

SPLIT = re.compile(r'(?<=[.!?])\s+(?=[«A-Z"“])')
strip = lambda s: re.sub(r'\s+', ' ', s.replace('«', '').replace('»', '')).strip()
tail = lambda s: re.sub(r'\s+', ' ', s.replace('«', '').replace('»', '')).rstrip()   # keeps the space or comma after a gap
norm = lambda s: re.sub(r'[.,;:!?…"“”]', ' ', s.lower().replace('’', "'")).split()

def versions():
    for t in TEXTS:
        for v in t['versions']:
            ps = [p[1] for p in v['paras'] if p and p[1]]
            if len(ps) >= 3:
                yield t, v, ps

LINK = {
    'reason': ['This is because', 'This happens because', 'This occurs because', 'This is due to the fact that', 'The reason is that', 'The reason for this is that'],
    'example': ['For example', 'For instance', 'As an example', 'To illustrate', 'To give an example'],
    'contrast': ['However', 'Nevertheless', 'Nonetheless', 'On the other hand', 'Even so', 'That said', 'Having said that'],
    'result': ['As a result', 'Consequently', 'Therefore', 'Because of this', 'For this reason', 'Thus', 'As a consequence', 'Hence'],
    'add': ['In addition', 'What is more', 'Moreover', 'Furthermore', 'Besides', 'Additionally'],
}
# OTHER RIGHT LINKERS (11 Dec 2026, pupils testing the essay games: right words were refused): accepted when typed, never used
# to pick the samples' sentences (LINK does that), so the rounds stay the same. Each fits at the start of a sentence, before a comma
# (reason: before a clause), in a formal essay.
ALSO = {
    'reason': ['This is mainly because', 'This is largely because', 'This is partly because', 'After all', 'The main reason is that'],
    'example': ['To give one example', 'As an illustration', 'By way of example'],
    'contrast': ['Despite this', 'In spite of this', 'All the same', 'Still', 'Yet', 'That being said', 'Even so', 'Then again', 'Be that as it may'],
    'result': ['As a result of this', 'Due to this', 'Accordingly', 'Because of that', 'For that reason', 'In consequence'],
    'add': ['Also', 'On top of that', 'On top of this', 'In addition to this', 'Further', 'Not only that', 'Apart from this', 'Apart from that', "What's more"],
}
JOBWORD = {'reason': 'gives a reason', 'example': 'gives an example', 'contrast': 'shows the other side', 'result': 'gives a result', 'add': 'adds a point'}
jobof = lambda span: next((j for j, ls in LINK.items() if any(norm(l) == norm(span) for l in ls)), None)

# every sentence that opens with a linker, with the sentence before it
LINKED = []
for t, v, ps in versions():
    for p in ps[1:-1]:
        ss = SPLIT.split(p.strip())
        for k, s in enumerate(ss):
            m = re.match(r'^«([^»]+)»(.*)$', s)
            if not k or not m: continue
            span = m.group(1).rstrip(',').strip(); j = jobof(span)
            if j: LINKED.append({'id': t['id'], 'pre': strip(ss[k - 1]), 'span': span, 'after': tail(m.group(2)), 'job': j})

rounds = []
def add(game, title, ask, r, n):
    r = dict(game=game, title=title, ask=ask, id='gwe-%s-%02d' % (game, n), **r); rounds.append(r)

# ── 1 · Either or (Swipe) ────────────────────────────────────────────────────
INFORMAL = [
    ("Kids today are glued to their phones 24/7.", "kids, glued to, 24/7", "Young people today spend a great deal of time on their phones."),
    ("Basically, homework is a total waste of time.", "basically, a total waste", "In short, homework is of little value."),
    ("I reckon fast food is kind of bad for you.", "I reckon, kind of", "I believe that fast food is harmful to our health."),
    ("Plus, it's way cheaper to take the bus.", "plus, it's, way cheaper", "What is more, it is far cheaper to travel by bus."),
    ("So yeah, I think school uniforms are pretty cool.", "so yeah, pretty cool", "On balance, I believe that school uniforms are a good idea."),
    ("Stuff like social media can really mess with your head.", "stuff like, mess with your head", "Social media can have a serious effect on our mental health."),
    ("Honestly, nobody reads books anymore.", "honestly, nobody … anymore", "It seems that fewer people read books than in the past."),
    ("Sport is super good for your health.", "super good, your", "Sport is extremely beneficial to our health."),
    ("Parents should chill about screen time.", "chill", "Parents should be less strict about screen time."),
    ("Big companies make a ton of money off ads.", "a ton of, off ads", "Large companies earn a great deal of money from advertising."),
    ("Anyway, cities have loads of traffic problems.", "anyway, loads of", "In any case, cities face serious traffic problems."),
    ("Getting a part-time job is no big deal for teens.", "no big deal, teens", "Having a part-time job is not difficult for teenagers."),
    ("Exams stress everyone out big time.", "stress … out, big time", "Exams cause a great deal of stress."),
    ("Online shopping is handy, but it kills local shops.", "handy, kills", "Online shopping is convenient, but it harms local businesses."),
    ("Tourists can be a real pain for people who live there.", "a real pain", "Tourism can cause problems for local residents."),
    ("Let's face it, cars are way too expensive.", "let's face it, way too", "Admittedly, cars are far too expensive."),
]
FORMAL = []
for t, v, ps in versions():
    for p in ps[1:-1]:
        s = SPLIT.split(p.strip())[0]
        m = re.match(r'^«([^»]+)»', s); w = strip(s)
        if m and 8 <= len(w.split()) <= 14 and not re.search(r"\b\w+'(s|t|re|ll|ve|d)\b", w):
            FORMAL.append((w, m.group(1).rstrip(',').strip()))
random.shuffle(FORMAL); random.shuffle(INFORMAL)
fi, ii = iter(FORMAL), iter(INFORMAL)
for n in range(12):
    nf = random.choice([2, 2, 3, 1])
    cards = [{'t': f, 'side': 1, 'why': 'Formal: «%s» and every word in full.' % k} for f, k in [next(fi) for _ in range(nf)]]
    for _ in range(4 - nf):
        line, cue, up = next(ii, None) or random.choice(INFORMAL)
        cards.append({'t': line, 'side': 0, 'why': 'Informal: ' + cue + '.', 'up': up})
    random.shuffle(cards)
    add('either', 'Either or', 'Would an examiner read this as formal or informal? Swipe each card to its side.',
        {'left': 'Informal', 'right': 'Formal', 'cards': cards, 'tag': 'register',
         'note': 'An essay keeps to the formal side: full forms, no chat words.'}, n + 1)

# ── 2 · Odd one out (Knock-out) ──────────────────────────────────────────────
ODD = [
    (['As a result', 'Consequently', 'Therefore'], 'This is because', 'give a result', 'This is because gives a reason: it looks back at why. The other three look forward to what follows.'),
    (['This is because', 'The reason is that', 'This happens because'], 'For this reason', 'give a reason', 'For this reason gives a result, even with "reason" in it: it means "so".'),
    (['However', 'Nevertheless', 'Even so'], 'Moreover', 'show the other side', 'Moreover adds a point on the same side.'),
    (['Moreover', 'Furthermore', 'What is more'], 'Nonetheless', 'add a point', 'Nonetheless shows the other side, like However.'),
    (['For example', 'For instance', 'To illustrate'], 'In particular', 'give an example', 'In particular singles out one thing; it does not bring in an example.'),
    (['All things considered', 'On balance', 'Weighing it all up'], 'At first glance', 'start a conclusion', 'At first glance gives a first impression, often in the opening or a body paragraph.'),
    (['Few people would deny that', 'It is a well-established fact that', 'There is a growing recognition that'], 'It follows that', 'open an essay', 'It follows that gives a result, so it needs something before it.'),
    (['I firmly believe that', 'In my view,', 'As far as I am concerned,'], 'It is widely believed that', 'give your own opinion', 'It is widely believed that says what many people think, not what you think.'),
    (['Although', 'Even though', 'While'], 'However', 'join two ideas in one sentence', 'However starts a new sentence (However, …); the other three join two clauses: Although it is cheap, it is slow.'),
    (['Despite', 'In spite of', 'Because of'], 'Although', 'come before a noun', 'Although comes before a whole clause: Although it rained… The others take a noun: Despite the rain…'),
    (['To sum up', 'In conclusion', 'All in all'], 'To begin with', 'start the last paragraph', 'To begin with starts the first point, not the last paragraph.'),
    (['There is no doubt that', 'It is clear that', 'Undoubtedly,'], 'It could be argued that', 'say something is certain', 'It could be argued that is careful, not certain: it brings in a view you may not share.'),
]
for n, (three, odd, job, why) in enumerate(ODD):
    add('odd', 'Odd one out', 'Three of these ' + job + '. Knock out the one that doesn\'t.',
        {'options': three + [odd], 'answer': odd, 'tag': 'linkers', 'note': why}, n + 1)

# ── 3 · Match (Pegs) ─────────────────────────────────────────────────────────
HALVES = [('Few people would', 'deny that …'), ('It is widely', 'believed that …'), ('There is no', 'doubt that …'),
    ('All things', 'considered, …'), ('On the', 'other hand, …'), ('As far as I am', 'concerned, …'), ('It is worth', 'weighing up …'),
    ('This is due', 'to the fact that …'), ('Last but', 'not least, …'), ('When it comes', 'to …'), ('Weighing it', 'all up, …'),
    ('It could be', 'argued that …'), ('By', 'contrast, …'), ('Having said', 'that, …'), ('Taking everything into', 'account, …'),
    ('It goes without', 'saying that …'), ('Generally', 'speaking, …'), ('To a certain', 'extent, …'), ('Not only', 'that, but …')]
CLASH = [{'It is widely', 'It could be'}, {'This is due', 'When it comes'}, {'Having said', 'It goes without'}]
def clash(a, b): return any(a in g and b in g for g in CLASH)
n = 0
pool = HALVES[:]
while n < 12:
    random.shuffle(pool); pick = []
    for h in pool:
        if len(pick) < 4 and not any(clash(h[0], p[0]) for p in pick): pick.append(h)
    n += 1
    add('match', 'Match', 'Each phrase is split in two. Pick up a peg, then tap the half it belongs to.',
        {'prompt': 'Put the halves back together.', 'pairs': [list(p) for p in pick], 'tag': 'fixed phrases',
         'note': 'These phrases never change their words: learn them whole.'}, n)

# ── 4 · Sort (Sort) ──────────────────────────────────────────────────────────
OPEN = ['Few people would deny that …', 'Over recent decades, …', 'There is a growing recognition that …', 'It is a well-established fact that …',
        'This essay will make clear where I stand on …', 'I intend to set out my personal view of …', 'In this essay I will explain why …']
BODY = ['Firstly, …', 'Another point that supports my view is that …', 'A further reason is that …', 'The main advantage of … is that …',
        'One serious drawback of … is that …', 'An additional consideration is that …', 'The key disadvantage of … is that …', 'Despite these benefits, …']
END = ['All things considered, …', 'To sum up, …', 'On balance, I believe that …', 'Weighing it all up, …', 'In conclusion, …', 'All in all, …']
for n in range(12):
    items = [[x, 0] for x in random.sample(OPEN, 2)] + [[x, 1] for x in random.sample(BODY, 2)] + [[x, 2] for x in random.sample(END, 2)]
    random.shuffle(items)
    add('sort', 'Sort', 'Where in an essay does each one go? Send each card to its pile before the ring burns out.',
        {'prompt': 'Where in an essay does each one go?', 'bins': ['Opening', 'Body', 'Ending'], 'items': items, 'tag': 'paragraphs',
         'note': 'The opening sets out the topic and your aim; a body paragraph makes one point; the ending weighs it all up.'}, n + 1)

# ── 5 · Multiple choice (Defuse) ─────────────────────────────────────────────
# the key word of a fixed phrase, in an essay sentence; the wrong wires are its near-synonyms, and none of
# them makes a phrase an examiner would accept (so no "effect" beside "impact", no "part" beside "role")
KEYW = [
    ('Few people would ___ that technology has changed the way we live.', 'deny', ['refuse', 'reject', 'decline'], 'Few people would deny that …'),
    ('All things ___, I believe that uniforms do more good than harm.', 'considered', ['thought', 'taken', 'weighed'], 'All things considered, …'),
    ('On ___, I believe that the advantages outweigh the drawbacks.', 'balance', ['scale', 'weight', 'equal'], 'On balance, …'),
    ('Weighing it all ___, the internet has made life easier.', 'up', ['out', 'over', 'in'], 'Weighing it all up, …'),
    ('This is ___ to the fact that prices have risen.', 'due', ['thanks', 'because', 'caused'], 'This is due to the fact that …'),
    ('As far as I am ___, homework should be optional.', 'concerned', ['worried', 'involved', 'interested'], 'As far as I am concerned, …'),
    ('It goes without ___ that exercise is good for us.', 'saying', ['telling', 'speaking', 'mentioning'], 'It goes without saying that …'),
    ('Taking everything into ___, I would choose to live in a city.', 'account', ['mind', 'view', 'notice'], 'Taking everything into account, …'),
    ('Last but not ___, public transport reduces pollution.', 'least', ['last', 'less', 'final'], 'Last but not least, …'),
    ('From my point of ___, schools should start later.', 'view', ['sight', 'look', 'opinion'], 'From my point of view, …'),
    ('I am firmly ___ that young people should learn to cook.', 'convinced', ['believed', 'thought', 'agreed'], 'I am firmly convinced that …'),
    ('Parents play a vital ___ in their children\'s education.', 'role', ['place', 'job', 'task'], 'play a vital role in …'),
    ('Social media has a significant ___ on teenagers.', 'impact', ['affect', 'result', 'change'], 'have a significant impact on …'),
    ('Campaigns can raise ___ of the dangers of smoking.', 'awareness', ['attention', 'knowledge', 'conscience'], 'raise awareness of …'),
    ('We should bear in ___ that not everyone can afford a car.', 'mind', ['head', 'memory', 'thought'], 'bear in mind that …'),
    ('In ___ years, more people have started working from home.', 'recent', ['last', 'late', 'newer'], 'In recent years, …'),
]
for n, (line, key, near_, phrase) in enumerate(KEYW):
    add('choose', 'Multiple choice', 'Cut the wire with the word that completes the phrase, before the fuse burns out.',
        {'prompt': line, 'options': [key] + near_, 'answer': key, 'tag': 'fixed phrases',
         'note': 'The phrase is «%s»: its words never change.' % phrase}, n + 1)

# ── 6 · Replace the chunk (Swing) ────────────────────────────────────────────
SWING = {
    'example': (['For instance', 'As an example', 'To illustrate'], ['Such as', 'Like', 'Especially', 'Including'],
                'Such as, like and especially come before a noun inside a sentence; they never start one.'),
    'reason': (['The reason is that', 'This happens because'], ['Because of this', 'For this reason', 'As a result', 'Therefore'],
               'Because of this, for this reason and as a result give a result: they point forward, not back to why.'),
    'result': (['Consequently', 'Therefore', 'As a consequence'], ['This is because', 'Due to', 'Since', 'Owing to'],
               'This is because gives a reason; due to and since cannot start a sentence on their own like this.'),
    'contrast': (['Nevertheless', 'Even so', 'That said'], ['Although', 'Despite', 'Whereas', 'In spite of'],
                 'Although, despite and whereas join ideas inside one sentence; they cannot stand before a comma like However.'),
    'add': (['Moreover', 'Furthermore', 'What is more'], ['Even so', 'Instead', 'Otherwise', 'Meanwhile'],
            'Even so shows the other side, instead swaps one thing for another, otherwise means "if not".'),
}
sw = [x for x in LINKED if x['id'] in {t['id'] for t in TEXTS[1::2]}]
random.shuffle(sw); n = 0; used = set(); perj = {}
for x in sw:
    if n >= 12 or (x['job'], x['span']) in used or perj.get(x['job'], 0) >= 3: continue
    perj[x['job']] = perj.get(x['job'], 0) + 1
    rights = [r for r in SWING[x['job']][0] if norm(r) != norm(x['span'])]
    if not rights: continue
    used.add((x['job'], x['span'])); n += 1
    right = random.choice(rights)
    add('pendulum', 'Replace the chunk', 'Which one can replace «%s» and keep the meaning?' % x['span'],
        {'context': x['span'] + x['after'],
         'line': '___' + x['after'], 'options': [right] + random.sample(SWING[x['job']][1], 3), 'answer': right,
         'labels': ['The sample', 'Same meaning, other words'], 'tag': 'linkers',
         'note': '«%s» %s; so does %s. %s' % (x['span'], JOBWORD[x['job']], right, SWING[x['job']][2])}, n)

# ── 7 · Rebuild (Forge) ──────────────────────────────────────────────────────
# cut by hand from the samples (5 Dec 2026): a chunk is a meaning group, never half of one, and no two
# chunks could swap and still make a sentence
rb = [
    ['as a result,', 'many diseases', 'could be treated', 'before they become serious'],
    ['consequently,', 'many pupils', 'feel tired at school', 'the next day'],
    ['for example,', 'many teenagers', 'learn English', 'by watching series', 'they love'],
    ['this is because', 'students can study', 'at any time', 'and in any place'],
    ['for example,', 'jobs in tourism and business', 'often require', 'a second language'],
    ['one effective solution', 'would be', 'to teach cooking', 'as part of the curriculum'],
    ['for example,', 'studying past wars', 'can help us', 'to avoid new ones'],
    ['this is because', 'machines', 'will take over', 'unpleasant and dangerous tasks'],
    ['for instance,', 'two PE lessons a week', 'can make', 'a real difference'],
    ['for example,', 'real-time translation', 'is already reducing', 'barriers between cultures'],
    ['nonetheless,', 'renewable energy', 'provides an effective answer', 'to pollution challenges'],
    ['this is because', 'we choose friends', 'who share our hobbies,', 'tastes and values'],
    ['admittedly,', 'it is not always practical', 'in bad weather', 'or on busy roads'],
    ['for example,', 'some workers', 'save up to', 'two hours a day'],
]
for n, tiles in enumerate(rb):
    add('order', 'Rebuild', 'Rebuild the sentence from its chunks. Tap them in order.',
        {'prompt': 'Rebuild the sentence from its chunks.', 'words': tiles, 'tag': 'sentences',
         'note': 'A body sentence: the linker first, then who or what, then what it does.'}, n + 1)

# ── 8 · Type the linker (Pairs) ──────────────────────────────────────────────
gp = [x for x in LINKED if x['id'] in {t['id'] for t in TEXTS[0::2]} and len(x['pre'].split()) <= 22 and len(x['after'].split()) <= 22]
random.shuffle(gp); n = 0; per = {}
for x in gp:
    if n >= 15 or per.get(x['job'], 0) >= 3: continue
    per[x['job']] = per.get(x['job'], 0) + 1; n += 1
    also = [l for l in LINK[x['job']] if norm(l) != norm(x['span'])][:3]
    add('gap', 'Type the linker', 'Type a linker that %s. The ring says which job.' % JOBWORD[x['job']],
        {'prompt': x['pre'] + ' ___ (%s)%s' % (x['job'], x['after']), 'answer': [x['span']] + [l for l in LINK[x['job']] + ALSO[x['job']] if norm(l) != norm(x['span'])],
         'tag': 'linkers', 'note': 'The sample says «%s». %s would do the same job.' % (x['span'], ', '.join(also))}, n)

# ── 9 · Make it formal (Flip) ────────────────────────────────────────────────
FORM = [
    ('Kids these days spend too much time online.', 'YOUNG', '', 'spend too much time online.', ['young people today', 'young people nowadays', 'young people these days', 'young people', 'many young people', 'today\'s young people', 'young people of today', 'the young people of today', 'young people in general']),
    ('Loads of people think that exams are unfair.', 'MANY', '', 'that exams are unfair.', ['many people believe', 'many people think', 'many people feel', 'many believe', 'many people argue', 'many people claim', 'many people consider', 'many people are convinced', 'many people are of the opinion', 'many people maintain', 'many students believe', 'many students think', 'many students feel', 'many think', 'many feel']),
    ('I reckon schools should start later.', 'BELIEVE', '', 'that schools should start later.', ['i believe', 'i firmly believe', 'i strongly believe', 'i truly believe', 'i personally believe', 'i honestly believe', 'i really believe', 'i do believe', 'personally i believe', 'personally, i believe']),
    ('Plus, it’s much cheaper.', 'MORE', '', ', it is much cheaper.', ['what is more']),
    ('On the flip side, it costs a lot.', 'HAND', '', ', it is expensive.', ['on the other hand']),
    ('So yeah, to wrap up, technology helps us.', 'SUM', '', ', technology helps us.', ['to sum up', 'in sum', 'to sum it up', 'to sum everything up', 'to sum things up']),
    ('It’s a big deal because it affects everyone.', 'MATTERS', 'This', 'it affects everyone.', ['matters because', 'matters as', 'matters since', 'really matters because', 'matters a great deal because', 'matters so much because', 'matters greatly because']),
    ('Stuff like this really bugs me.', 'SERIOUS', 'This is', '.', ['a serious problem', 'a serious issue', 'a serious matter', 'a very serious problem', 'a very serious issue', 'a serious concern', 'a very serious matter', 'a really serious problem', 'an extremely serious problem', 'quite a serious problem', 'a serious one']),
    ('Anyway, the decision is yours.', 'CASE', '', ', the decision is yours.', ['in any case', 'whatever the case', 'whatever the case may be', 'in either case']),
    ('It’s super important to recycle.', 'ESSENTIAL', 'It', 'to recycle.', ['is essential', 'is absolutely essential', 'is truly essential', 'is really essential', 'is extremely essential']),
    ('There’s a ton of traffic in cities.', 'GREAT', 'There is', 'traffic in cities.', ['a great deal of', 'a great amount of', 'a great quantity of', 'a very great deal of']),
    ('Lots of teens can’t afford it.', 'MANY', '', 'cannot afford it.', ['many teenagers', 'many young people', 'many teens', 'many adolescents', 'many students', 'many young adults']),
]
cap = lambda x: x[0].upper() + x[1:]
for n, (inf, key, a, b, acc) in enumerate(FORM):
    stem = ((a + ' ') if a else '') + '___' + ((' ' + b) if not b.startswith((',', '.')) else b)
    add('transform', 'Make it formal', 'Make it formal. Turn the card over and complete it with two to five words, using the key word.',
        {'prompt': inf, 'keyword': key, 'stem': stem, 'answer': acc, 'tag': 'register',
         'note': 'Formal: ' + cap(stem.replace('___', acc[0]).replace(' ,', ','))}, n + 1)

# ── 10 · Fix it (Hunt) ───────────────────────────────────────────────────────
SLIPS = [
    ('Students must to wear a uniform at school.', 'must to', ['must', 'have to', 'need to', 'should'], 'Must is followed by the verb alone: must wear.'),
    ('We would of saved a lot of money.', 'of', ['have', "'ve"], 'Would have: "would of" is how it sounds, not how it is written.'),
    ('Cities are more busier than villages.', 'more busier', ['busier', 'more busy'], 'One comparative at a time: busier.'),
    ('There is some problems with this idea.', 'is', ['are'], 'There are + plural: there are some problems.'),
    ('Teenagers need more time for relax.', 'for relax', ['to relax', 'for relaxing', 'for relaxation'], 'Time to relax (or time for relaxation).'),
    ('This is specially true for teenagers.', 'specially', ['especially', 'particularly', 'above all'], 'Especially means "above all"; specially means "for one purpose".'),
    ('Everybody have a phone nowadays.', 'have', ['has'], 'Everybody is singular: everybody has.'),
    ('Many people depends on their cars.', 'depends', ['depend', 'rely'], 'Many people is plural: people depend.'),
    ('I am agree that homework is useful.', 'am agree', ['agree', 'totally agree', 'strongly agree', 'do agree', 'fully agree', 'completely agree', 'think'], 'Agree is a verb: I agree.'),
    ('It depends of the person.', 'of', ['on', 'upon'], 'From Portuguese: "depende de", but in English it depends on.'),
    ('People spend a lot of money in clothes.', 'in', ['on'], 'Spend money on something.'),
    ('Technology has a big impact in our lives.', 'in', ['on'], 'An impact on something.'),
    ('The most of people own a car.', 'The most of', ['Most', 'most', 'The majority of', 'the majority of'], 'Most people, without the and of.'),
    ('Despite of the cost, it is worth it.', 'Despite of', ['Despite', 'despite', 'In spite of', 'in spite of'], 'Despite the cost, or in spite of the cost: never despite of.'),
    ('This make people happier.', 'make', ['makes', 'made'], 'This is singular: this makes.'),
    ('Young people are more interested on sport.', 'on', ['in'], 'Interested in something.'),
    ('I have lived here since five years.', 'since', ['for'], 'From Portuguese: "há cinco anos". For a period, since a point in time.'),
    ('In my opinion I think that uniforms are a good idea.', ['In my opinion', 'I think'], [''], 'Either one says it: In my opinion, … or I think …'),
]
n = 0
for s, wrong, ans, note in SLIPS:
    if ans == ['']: continue
    n += 1
    add('correct', 'Fix it', 'One part of this sentence would make an examiner stop. Tap it, then type what should go there.',
        {'sentence': s, 'wrong': wrong, 'answer': ans, 'tag': 'accuracy', 'note': note}, n)

out = {'topic': 'Essay', 'focus': 'Words: the phrases, linkers and register an essay needs.', 'note': 'Challenge 2 · Words for essays: ten exercises, one per tile. Built by tools/build-words-board.py; do not edit by hand.', 'rounds': rounds}
p = ROOT / 'data/challenge/game-writing-essay.json'
p.write_text(json.dumps(out, ensure_ascii=False, indent=1) + '\n')
from collections import Counter
print(p.relative_to(ROOT), len(rounds), dict(Counter(r['game'] for r in rounds)))
# the board's index (5 Dec 2026): boardgame.html asks only for the topics listed there
ix = ROOT / 'data/challenge/game-index.json'
idx = json.loads(ix.read_text())
if 'writing-essay' not in idx['ids']:
    idx['ids'] = sorted(idx['ids'] + ['writing-essay'])
    ix.write_text(json.dumps(idx, ensure_ascii=False, indent=1))
