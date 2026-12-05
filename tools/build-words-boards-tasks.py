#!/usr/bin/env python3
"""Challenge 2 · Words for emails, articles, reviews, reports and stories (owner, 5 Dec 2026:
"fixing challenge 2 for now"; "MOTION always wins over static exercises").

Essays' board is tools/build-words-board.py. This one writes, for each other task,
data/challenge/game-writing-<task>.json: ten exercises, one per tile, each in its own moving
interface, none repeated (boardgame.html plays each format once a board):

  either    Either or          Swipe       the task's two registers or genres, tilting cards
  odd       Odd one out        Knock-out   three phrases of one job, one tempting impostor
  match     Match              Pegs        the task's fixed phrases, split at their key word
  sort      Sort               Sort        three of the task's jobs, two phrases each, against the ring
  choose    Multiple choice    Defuse      the key word of a phrase against its near misses
  pendulum  Replace the chunk  Swing       same job, other words; the near misses from a job next door
  order     Rebuild            Forge       an Answer A sentence from hand-cut chunks
  gap       Type the key word  Pairs       a phrase from the task's bank, its key word typed
  transform Make it …          Flip        key word, as in Use of English Part 4
  correct   Fix it             Hunt        the slips B2 pupils make in this task

Where a machine would guess (near misses, accepted answers, chunks, slips), the items are written
by hand below; the rest comes from the task's own phrase bank (data/writing/phrases-by-job.json)
and its Samples (data/writing/samples/<task>.json). Every typed answer lists each form an examiner
would accept. Run again when the bank or the samples change:  python3 tools/build-words-boards-tasks.py
"""
import json, random, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BANK = json.loads((ROOT / 'data/writing/phrases-by-job.json').read_text())
JOBNAME = {j['id']: j['name'] for j in BANK['jobs']}
clean = lambda t: re.sub(r'\s+', ' ', t.replace('[', '').replace(']', '')).strip()
key_of = lambda t: (re.search(r'\[([^\]]+)\]', t) or [None, None])[1]
low1 = lambda s: s[:1].lower() + s[1:]
SPLIT = re.compile(r'(?<=[.!?])\s+(?=[«A-Z"“])')
strip = lambda s: re.sub(r'\s+', ' ', s.replace('«', '').replace('»', '')).strip()


def bank(task):
    out = {}
    for j in BANK['jobs']:
        ps = [p for p in j['phrases'] if task in p['for']]
        if ps: out[j['id']] = ps
    return out


ALLJOB = {j['id']: j['phrases'] for j in BANK['jobs']}
PAIR = {'reason': 'result', 'result': 'reason', 'add': 'contrast', 'contrast': 'add', 'example': 'reason', 'start': 'finish',
        'finish': 'start', 'good': 'bad', 'bad': 'good', 'time': 'happen', 'happen': 'time', 'feel': 'tension', 'tension': 'feel',
        'open-email': 'signoff', 'signoff': 'open-email', 'ask': 'react', 'react': 'ask', 'opinion': 'people', 'people': 'opinion',
        'recommend': 'opinion', 'reader': 'opinion'}

SAMPLE = {'email': 'emails', 'article': 'articles', 'review': 'reviews', 'report': 'reports', 'story': 'story', 'essay': 'essays'}
AMB = re.compile(r'^(To sum up|In short|All in all|In conclusion|Overall|On balance|All things considered|To conclude|As far as I.m concerned|For me personally|In my opinion|Personally)', re.I)


def body_lines(task, kind=None):
    """first sentences of body paragraphs, every answer (A–D), for the genre or register swipe"""
    d = json.loads((ROOT / f'data/writing/samples/{SAMPLE[task]}.json').read_text())
    out = []
    for x in d['texts']:
        if kind and x.get('kind') != kind: continue
        for v in x['versions']:
            ps = [p[1] for p in v['paras'] if p and p[1]]
            for p in (ps[1:-1] if len(ps) > 2 else ps):
                s = strip(SPLIT.split(p.strip())[0])
                if 8 <= len(s.split()) <= 22 and not AMB.match(s) and not s.startswith(('Dear', 'Hi ', 'Yours')): out.append(s)
    return list(dict.fromkeys(out))


# ── by hand: per task ─────────────────────────────────────────────────────────
T = {
 'email': dict(
  focus='Words: the openings, requests, register and sign-offs an email needs.',
  either=('Informal', 'Formal', ('email', 'Informal'), ('email', 'Formal'),
          'Informal: to a friend, chatty, short forms.', 'Formal: to someone you do not know, every word in full.',
          'Would this line go to a friend (informal) or to someone you do not know (formal)? Swipe each card to its side.'),
  sort=(['Opening', 'Asking', 'Signing off'], ['open-email', 'ask', 'signoff']),
  choose=[
   ('Yours ___, (you began: Dear Sir or Madam)', 'faithfully', ['truly', 'honestly', 'kindly'], 'Dear Sir or Madam → Yours faithfully.'),
   ('I look ___ to hearing from you.', 'forward', ['ahead', 'onward', 'keen'], 'I look forward to hearing from you: the words never change.'),
   ('Would it be ___ to change my booking to July?', 'possible', ['able', 'capable', 'likely'], 'Would it be possible to …? People are able; things are possible.'),
   ('___ on your news! You must be so proud.', 'Congratulations', ['Celebrations', 'Compliments', 'Greetings'], 'Congratulations on …!'),
   ('I am writing to ___ for the position of receptionist.', 'apply', ['candidate', 'postulate', 'solicit'], 'Apply for a job. From Portuguese: candidatar-se is apply for, never candidate.'),
   ('Could you please ___ me whether the price includes meals?', 'tell', ['say', 'explain', 'speak'], 'Tell me whether …: say and explain never take me straight after them.')],
  order=[['before I complete', 'my application,', 'I would be grateful', 'for some further details'],
         ['in addition,', 'the air conditioning', 'did not work at all,', 'despite two calls to reception'],
         ['let me know', 'by the end of the month', 'so I can', 'count numbers'],
         ['just let me know', 'what suits you best,', "and I'll book the tickets", 'once you confirm'],
         ['if the whole weekend', 'is too much,', 'you could always come', 'just for the Saturday'],
         ['what should have been', 'a relaxing holiday', 'became a genuinely', 'uncomfortable one']],
  flip=('Make it formal', 'Make it formal. Turn the card over and complete it with two to five words, using the key word.', [
   ('Hi! I want to know about the summer course.', 'ENQUIRE', 'I am writing', 'the summer course.', ['to enquire about']),
   ('Can you tell me the price?', 'GRATEFUL', 'I would', 'tell me the price.', ['be grateful if you could', 'be very grateful if you could']),
   ('Write back soon!', 'FORWARD', 'I', 'from you.', ['look forward to hearing', 'am looking forward to hearing']),
   ('Thanks a lot for helping me.', 'ASSISTANCE', 'Thank you very much', '.', ['for your assistance', 'for all your assistance']),
   ("The room wasn't what I expected at all.", 'DISAPPOINTED', 'I was', 'the room.', ['disappointed with', 'very disappointed with', 'extremely disappointed with', 'disappointed by', 'very disappointed by']),
   ('Is it OK if I pay later?', 'POSSIBLE', 'Would', 'pay later?', ['it be possible to', 'it be possible for me to'])]),
  slips=[
   ('I look forward to hear from you.', 'hear', ['hearing'], 'Look forward to + -ing: I look forward to hearing from you.'),
   ('I am writing to ask for some informations about the course.', 'informations', ['information', 'details'], 'Information has no plural: some information.'),
   ('Could you explain me how to register?', 'explain me', ['explain to me', 'explain'], 'From Portuguese: explicar-me. In English you explain something to someone.'),
   ('I would like to apply to the job of receptionist.', 'to', ['for'], 'Apply for a job; apply to a company.'),
   ('I am very interested on your summer course.', 'on', ['in'], 'Interested in something.'),
   ('I am writing you to complain about my stay.', 'writing you', ['writing to you', 'writing'], 'In a formal email: I am writing to complain (or writing to you).')]),
 'article': dict(
  focus='Words: talking to the reader, adding points and ending an article.',
  either=('Essay', 'Article', ('essay', None), ('article', None),
          'Essay: weighs a question for a teacher, formal and careful.', 'Article: talks to the magazine\'s readers, lively and personal.',
          'Is this line from an essay or a magazine article? Swipe each card to its side.'),
  sort=(['Talking to the reader', 'Adding a point', 'Ending'], ['reader', 'add', 'finish']),
  choose=[
   ('Believe it or ___, most teenagers sleep less than seven hours.', 'not', ['no', 'never', 'nothing'], 'Believe it or not, …'),
   ("Let's ___ it, nobody enjoys exams.", 'face', ['see', 'look', 'meet'], "Let's face it: say it like it is."),
   ("It's hard to ___ life without smartphones.", 'imagine', ['think', 'believe', 'suppose'], "It's hard to imagine life without …"),
   ('___ a world where nobody has a phone.', 'Imagine', ['Think', 'Dream', 'Wonder'], 'Imagine a world where … pulls the reader in.'),
   ('All in ___, the trip was worth every cent.', 'all', ['total', 'whole', 'everything'], 'All in all, …'),
   ("On ___ of that, it's completely free.", 'top', ['above', 'over', 'side'], 'On top of that, … adds one more point.')],
  order=[['on top of that,', 'they make us compare', 'our lives', "with other people's perfect photos"],
         ['these apps were designed', 'to keep us scrolling,', 'not to make us', 'happier'],
         ['if you often skip breakfast,', 'for example,', 'try preparing something simple', 'the night before'],
         ["it's hard to imagine", 'life without our smartphones,', 'but perhaps that is', 'exactly the problem'],
         ['in short,', 'staying healthy as a student', "isn't about", 'big, expensive changes'],
         ["if you haven't visited", 'Sintra yet,', 'make sure you do', "— you won't regret it!"]],
  flip=('Talk to the reader', 'Talk to the reader. Turn the card over and complete it with two to five words, using the key word.', [
   ('This is surprising: teenagers need nine hours of sleep.', 'NOT', '', ', teenagers need nine hours of sleep.', ['Believe it or not']),
   ('Everybody knows that nobody enjoys exams.', 'FACE', '', ', nobody enjoys exams.', ["Let's face it", 'Let us face it']),
   ('Think about a world without cars.', 'IMAGINE', '', 'without cars.', ['Imagine a world', 'Just imagine a world']),
   ('You probably did not know that cats sleep sixteen hours a day.', 'SURPRISED', 'You may', 'that cats sleep sixteen hours a day.', ['be surprised to learn', 'be surprised to hear', 'be surprised to know']),
   ('It would be good if school started later.', 'GREAT', "Wouldn't", 'school started later?', ['it be great if']),
   ('Also, it costs nothing.', 'TOP', '', ', it costs nothing.', ['On top of that', 'On top of this'])]),
  slips=[
   ('Imagine a world where nobody have a phone.', 'have', ['has'], 'Nobody is singular: nobody has.'),
   ('Believe or not, teenagers need more sleep than adults.', 'Believe or not', ['Believe it or not'], 'Believe it or not: the it stays.'),
   ('Lets face it, exams are stressful for everyone.', 'Lets', ["Let's", 'Let us'], "Let's = let us; lets is the verb (she lets me go)."),
   ('Everyone knows that sport is good for the health.', 'the health', ['your health', 'our health', 'health'], 'From Portuguese "faz bem à saúde": good for your health.'),
   ('Have you ever wondered why do we dream?', 'why do we dream', ['why we dream'], 'Inside a question like this the order is a statement\'s: why we dream.'),
   ('It is the most beautiful place I have ever been.', 'been', ['been to', 'visited'], 'Been to a place: the most beautiful place I have ever been to.')]),
 'review': dict(
  focus='Words: praise, the drawback and the recommendation a review needs.',
  either=('Report', 'Review', ('report', None), ('review', None),
          'Report: findings for someone in charge, formal, with headings.', 'Review: your own experience, then a recommendation.',
          'Is this line from a report or a review? Swipe each card to its side.'),
  sort=(['Praise', 'The other side', 'Recommending'], ['good', 'contrast', 'recommend']),
  choose=[
   ('What ___ me most was the acting.', 'impressed', ['impressioned', 'admired', 'liked'], 'What impressed me most was …'),
   ('By ___ the best part was the final song.', 'far', ['much', 'very', 'long'], 'By far the best …'),
   ('The ___ of the evening was the final song.', 'highlight', ['highest', 'top', 'high'], 'The highlight of … was …'),
   ('For anyone who loves music, this concert is a ___.', 'must', ['need', 'duty', 'should'], 'For anyone who …, it is a must.'),
   ('This is a film you cannot ___ to miss.', 'afford', ['allow', 'permit', 'risk'], 'You cannot afford to miss it.'),
   ('I would strongly ___ it to anyone who likes history.', 'recommend', ['advise', 'propose', 'indicate'], 'I would strongly recommend it to anyone who …')],
  order=[['regarded as one of', 'the most trusted travel guides,', 'it has', 'very few rivals'],
         ['I went there last weekend', 'to celebrate my birthday,', 'and it exceeded', 'all my expectations'],
         ['what I personally loved', 'was that the examples', 'come from everyday life,', 'not just from business'],
         ['I guarantee that', 'it will not disappoint', 'anyone who is', 'a fan of live music'],
         ['located in', 'a converted Victorian house,', 'it remains an emblematic place', 'for celebrations in our town'],
         ['I expected a simple comedy,', 'but the main character', 'surprised me', 'in the best possible way']],
  flip=('Say it like a reviewer', 'Say it like a reviewer. Turn the card over and complete it with two to five words, using the key word.', [
   ('The best thing was the music.', 'HIGHLIGHT', 'The', 'the music.', ['highlight was', 'real highlight was', 'highlight for me was']),
   ('I liked the acting most.', 'IMPRESSED', 'What', 'the acting.', ['impressed me most was', 'impressed me the most was']),
   ('You really have to see it if you love film.', 'MUST', 'For anyone who loves film, it is', '.', ['a must', 'an absolute must', 'a real must']),
   ('The hotel was not perfect.', 'IDEAL', 'The hotel was', '.', ['far from ideal', 'not ideal', 'less than ideal', 'not entirely ideal']),
   ('I really think everyone should go.', 'RECOMMEND', 'I', 'it to everyone.', ['would strongly recommend', 'would highly recommend', 'would recommend', 'strongly recommend', 'highly recommend']),
   ('Do not miss this film.', 'AFFORD', 'This is a film you', 'miss.', ['cannot afford to', 'can not afford to', "can't afford to"])]),
  slips=[
   ('I recommend you to see this film.', 'you to see', ['seeing', 'that you see'], 'Recommend + -ing, or recommend that you see it.'),
   ('I was very boring during the second half.', 'boring', ['bored'], 'Bored is how you feel; boring is what bores you.'),
   ('The ticket worths every cent.', 'worths', ['is worth'], 'Worth is not a verb: it is worth every cent.'),
   ('The hotel has a beautiful view to the sea.', 'to', ['of', 'over'], 'A view of the sea.'),
   ('I enjoyed very much the concert.', 'enjoyed very much the concert', ['enjoyed the concert very much'], 'The thing you enjoyed comes straight after the verb: enjoyed the concert very much.'),
   ('Personally, I am convinced that is the best book of the year.', 'that is', ['that it is', 'that this is'], 'English needs a subject: that it is.')]),
 'report': dict(
  focus='Words: the aim, what people think, the problems and the recommendations a report needs.',
  either=('Review', 'Report', ('review', None), ('report', None),
          'Review: your own experience, then a recommendation.', 'Report: findings for someone in charge, formal, with headings.',
          'Is this line from a review or a report? Swipe each card to its side.'),
  sort=(['What people think', 'What it leads to', 'Recommending'], ['people', 'result', 'recommend']),
  choose=[
   ('The ___ of this report is to assess the school canteen.', 'aim', ['finality', 'target', 'end'], 'The aim of this report is to … (From Portuguese: finalidade is aim or purpose.)'),
   ('It was generally ___ that the library is too small.', 'agreed', ['accorded', 'concorded', 'agreeing'], 'It was generally agreed that … (From Portuguese: concordar is agree.)'),
   ('According to those ___, the food is too expensive.', 'surveyed', ['inquired', 'investigated', 'researched'], 'According to those surveyed, …'),
   ('There was a broad ___ that changes are needed.', 'consensus', ['consent', 'census', 'sense'], 'There was a broad consensus that …'),
   ('It would be ___ to open the library at weekends.', 'advisable', ['advised', 'advising', 'adviceable'], 'It would be advisable to …'),
   ('This has ___ to a fall in the number of members.', 'led', ['lead', 'caused', 'made'], 'This has led to … (lead, led, led).')],
  order=[['in order to improve,', 'I would strongly recommend', 'adding more desks', 'and chairs'],
         ['the findings are drawn', 'from interviews and feedback', 'obtained during', 'the visit'],
         ['one positive aspect', 'worth noting is that', 'the activities were', 'clearly organised'],
         ['less satisfactory, however,', 'was the fact that', 'the computers', 'frequently break down'],
         ['one key recommendation', 'would be to replace', 'the oldest computers', 'with modern equipment'],
         ['it was felt that', 'the employees were supportive', 'and happy to explain', 'procedures']],
  flip=('Make it formal', 'Make it formal. Turn the card over and complete it with two to five words, using the key word.', [
   ('This report is about the school canteen.', 'AIM', 'The', 'assess the school canteen.', ['aim of this report is to', 'aim of the report is to']),
   ('Most students said the library is too small.', 'AGREED', 'It', 'the library is too small.', ['was generally agreed that', 'was agreed that', 'was widely agreed that']),
   ('The students we asked think the food is expensive.', 'SURVEYED', 'According', ', the food is expensive.', ['to those surveyed', 'to the students surveyed', 'to the people surveyed']),
   ('They should open the library at weekends.', 'ADVISABLE', 'It', 'open the library at weekends.', ['would be advisable to', 'is advisable to']),
   ('Because of this, fewer people come.', 'LED', 'This', 'fewer visitors.', ['has led to', 'led to']),
   ('Loads of people complained about the noise.', 'CONCERN', 'One major', 'the noise.', ['concern was', 'concern expressed was', 'concern raised was'])]),
  slips=[
   ('The aim of this report is present the results of a survey.', 'is present', ['is to present'], 'The aim is to + verb.'),
   ('Most of the students thinks that the canteen is too small.', 'thinks', ['think'], 'Most of the students is plural: they think.'),
   ('It would be advisable to opening the library earlier.', 'opening', ['open'], 'Advisable to + verb: to open.'),
   ('According to me, the canteen is too small.', 'According to me', ['In my view', 'In my opinion'], 'According to is for other people\'s views; for your own, In my view.'),
   ('There were a lot of complains about the noise.', 'complains', ['complaints'], 'Complaint is the noun; complain is the verb.'),
   ('This has lead to a fall in numbers.', 'lead', ['led'], 'Lead, led, led: this has led to …')]),
 'story': dict(
  focus='Words: moving through time, feelings and tension in a story.',
  either=('Article', 'Story', ('article', None), ('story', None),
          'Article: talks to readers about a topic, in the present.', 'Story: characters and events, told in the past.',
          'Is this line from a story or a magazine article? Swipe each card to its side.'),
  sort=(['Moving through time', 'Feelings', 'Tension'], ['time', 'feel', 'tension']),
  choose=[
   ('Little did she ___ that she was being followed.', 'know', ['knew', 'known', 'knowing'], 'After Little did she, the verb stays bare: Little did she know …'),
   ('No ___ had he arrived than the phone rang.', 'sooner', ['later', 'faster', 'earlier'], 'No sooner had he … than …'),
   ('To my ___, the door was wide open.', 'horror', ['horrible', 'fear', 'scary'], 'To my horror, …'),
   ('A wave of ___ swept over me.', 'panic', ['panicked', 'panicking', 'scared'], 'A wave of panic: a noun after of.'),
   ('It ___ out that the stranger was her uncle.', 'turned', ['came', 'went', 'found'], 'It turned out that …'),
   ('By the ___ we arrived, the film had started.', 'time', ['moment', 'hour', 'minute'], 'By the time …, … had …')],
  order=[['feeling slightly nervous,', 'Emma walked up', 'the steps', 'and onto the plane'],
         ['in the weeks that followed,', 'Emma told the story', 'to everyone', 'she knew'],
         ['looking back now,', 'he feels grateful', 'for that', 'wrong number'],
         ['while his instructor', 'checked the equipment,', 'Tom wandered', 'along the reef'],
         ['the moment the phone', 'was charged,', 'he hurried', 'to set it up'],
         ['Jack and Pedro were trekking', 'through the mountains', 'on the first day', 'of their holidays']],
  flip=('Make it dramatic', 'Make it dramatic. Turn the card over and complete it with two to five words, using the key word.', [
   ('Suddenly a dog appeared.', 'NOWHERE', '', ', a dog appeared.', ['Out of nowhere']),
   ('She did not know that someone was following her.', 'LITTLE', '', 'that someone was following her.', ['Little did she know']),
   ('He arrived and then the phone rang.', 'SOONER', 'No', 'than the phone rang.', ['sooner had he arrived']),
   ('I was very frightened because the door was open.', 'HORROR', '', ', the door was open.', ['To my horror', 'Much to my horror']),
   ('Later she discovered that the man was her uncle.', 'TURNED', 'It', 'the man was her uncle.', ['turned out that', 'later turned out that']),
   ('I was so surprised that I could not speak.', 'BELIEVE', 'I', 'my eyes.', ["couldn't believe", 'could not believe', 'could hardly believe'])]),
  slips=[
   ('When I arrived at the station, the train already left.', 'already left', ['had already left'], 'Past perfect for what happened before: had already left.'),
   ('She was so tired that she fall asleep on the sofa.', 'fall', ['fell'], 'A story is told in the past: fall, fell, fallen.'),
   ('Suddenly, I listened a strange noise outside.', 'listened', ['heard'], 'You hear a noise (it reaches you); you listen to music (you choose to).'),
   ('While I was walking home, I was seeing a strange light.', 'was seeing', ['saw'], 'See is not used in the -ing form here: I saw.'),
   ('No sooner I had arrived than it started to rain.', 'I had', ['had I'], 'After No sooner, had comes before the subject.'),
   ('Little she knew that he was waiting for her.', 'she knew', ['did she know'], 'After Little at the start: did she know.')]),
}


# other words with the same first letter that make the phrase just as good (never a Not yet for them)
ALSO = {'great': ['good']}


def build(task):
    random.seed('words-' + task)
    B, C = bank(task), T[task]
    rounds = []

    def add(game, title, ask, r, n):
        rounds.append(dict(game=game, title=title, ask=ask, id='gw%s-%s-%02d' % (task[:2], game, n), **r))

    # 1 · Either or (Swipe)
    left, right, (lt, lk), (rt, rk), lwhy, rwhy, ask = C['either']
    L, R = body_lines(lt, lk), body_lines(rt, rk)
    if lt == 'email': L, R = body_lines('email', 'Informal'), body_lines('email', 'Formal')
    random.shuffle(L); random.shuffle(R)
    li, ri = iter(L * 3), iter(R * 3)
    for n in range(8):
        k = random.choice([2, 2, 1, 3])
        cards = [{'t': next(ri), 'side': 1, 'why': rwhy} for _ in range(k)] + [{'t': next(li), 'side': 0, 'why': lwhy} for _ in range(4 - k)]
        random.shuffle(cards)
        add('either', 'Either or', ask, {'left': left, 'right': right, 'cards': cards, 'tag': 'register' if lt == 'email' else 'genre',
            'note': lwhy + ' ' + rwhy}, n + 1)

    # 2 · Odd one out (Knock-out): three of one job, one from the job next door
    n = 0
    for job, ps in B.items():
        if len(ps) < 3 or job not in PAIR: continue
        imp = [p for p in ALLJOB.get(PAIR[job], []) if clean(p['t']) not in {clean(q['t']) for q in ps}]
        if not imp: continue
        for _ in range(2 if len(ps) >= 4 else 1):
            three = [clean(p['t']) for p in random.sample(ps, 3)]; odd = clean(random.choice(imp)['t'])
            n += 1
            add('odd', 'Odd one out', 'Three of these %s. Knock out the one that doesn\'t.' % low1(JOBNAME[job]),
                {'options': three + [odd], 'answer': odd, 'tag': 'phrases',
                 'note': '«%s» is a phrase to %s; the other three %s.' % (odd, low1(JOBNAME[PAIR[job]]), low1(JOBNAME[job]))}, n)

    # 3 · Match (Pegs): the task's phrases, split at the key word
    halves = []
    for ps in B.values():
        for p in ps:
            t = p['t']; m = re.search(r'\[([^\]]+)\]', t)
            if not m or t.startswith('…'): continue
            if m.start() == 0:
                rest = clean(t[m.end():])
                if len(rest.split()) < 2: continue
                halves.append((m.group(1) + (',' if rest.startswith(',') else ''), rest.lstrip(', ')))
            else:
                right = clean(t[m.start():])
                if len(right.replace('…', '').split()) >= 2: halves.append((clean(t[:m.start()]), right))
    real = lambda x: [w for w in x.replace('…', ' ').replace(',', ' ').split()]
    # each half must carry real words: never "However, | …" or "The | aim of …"
    halves = [h for h in dict.fromkeys(halves) if len(real(h[1])) >= 2 and (len(real(h[0])) >= 2 or len(h[0].strip(',')) >= 5)]
    for n in range(8):
        random.shuffle(halves); pick = []
        for h in halves:
            if len(pick) < 4 and all(h[0] != p[0] and h[1].split()[0] != p[1].split()[0] for p in pick): pick.append(h)
        add('match', 'Match', 'Each phrase is split in two. Pick up a peg, then tap the half it belongs to.',
            {'prompt': 'Put the halves back together.', 'pairs': [list(p) for p in pick], 'tag': 'fixed phrases',
             'note': 'These phrases never change their words: learn them whole.'}, n + 1)

    # 4 · Sort: three of the task's jobs, two phrases each
    bins, jobs = C['sort']
    for n in range(8):
        items = []
        for k, j in enumerate(jobs):
            for p in random.sample(B[j], min(2, len(B[j]))): items.append([clean(p['t']), k])
        random.shuffle(items)
        add('sort', 'Sort', 'What does each one do? Send each card to its pile before the ring burns out.',
            {'prompt': 'What does each one do?', 'bins': bins, 'items': items, 'tag': 'phrases',
             'note': ' · '.join('%s: %s' % (b, JOBNAME[j].lower()) for b, j in zip(bins, jobs)) + '.'}, n + 1)

    # 5 · Multiple choice (Defuse), by hand
    for n, (line, key, near, why) in enumerate(C['choose']):
        add('choose', 'Multiple choice', 'Cut the wire with the word that completes the phrase, before the fuse burns out.',
            {'prompt': line, 'options': [key] + near, 'answer': key, 'tag': 'fixed phrases', 'note': why}, n + 1)

    # 6 · Replace the chunk (Swing): same job, same grammar; the near misses from the job next door
    n = 0
    for job, ps in B.items():
        if job not in PAIR or n >= 8: continue
        near = [clean(p['t']) for p in ALLJOB.get(PAIR[job], []) if clean(p['t']) not in {clean(q['t']) for q in ps}]
        for p in ps:
            if p['t'].startswith('…'): continue
            same = [q for q in ps if q is not p and q.get('g') == p.get('g') and not q['t'].startswith('…')]
            if not same or len(near) < 3 or n >= 8: continue
            right = clean(random.choice(same)['t']); n += 1
            add('pendulum', 'Replace the chunk', 'Which one can replace «%s» and keep the meaning?' % clean(p['t']),
                {'context': clean(p['t']), 'line': '___', 'options': [right] + random.sample(near, 3), 'answer': right,
                 'labels': ['The phrase', 'Same job, other words'], 'tag': 'phrases',
                 'note': 'Both %s. The others are phrases to %s.' % (low1(JOBNAME[job]), low1(JOBNAME[PAIR[job]]))}, n)

    # 7 · Rebuild (Forge): Answer A sentences, cut by hand
    for n, tiles in enumerate(C['order']):
        add('order', 'Rebuild', 'Rebuild the sentence from its chunks. Tap them in order.',
            {'prompt': 'Rebuild the sentence from its chunks.', 'words': tiles, 'tag': 'sentences',
             'note': 'A sentence from Answer A, the guided ' + task + '.'}, n + 1)

    # 8 · Type the key word (Pairs): the bank's phrases; the key word is unique to the phrase
    # a phrase whose other words leave only its key word to find (never "___, …" with a first letter alone)
    gp = [p for ps in B.values() for p in ps if key_of(p['t']) and len(key_of(p['t'])) >= 3
          and len(re.sub(r'\[[^\]]+\]', '', p['t']).replace('…', '').replace(',', ' ').split()) >= 2]
    random.shuffle(gp)
    for n, p in enumerate(gp[:10]):
        k = key_of(p['t']); line = re.sub(r'\[[^\]]+\]', '___', p['t'], count=1).replace('[', '').replace(']', '')
        add('gap', 'Type the key word', 'Type the word that completes the phrase. Its first letter is in brackets.',
            {'prompt': line + ' (%s…)' % k[0], 'answer': list(dict.fromkeys([k, k.lower()] + ALSO.get(k.lower(), []))), 'tag': 'phrases',
             'note': '«%s»: %s.' % (clean(p['t']), low1(p.get('g', '')).strip() or 'learn it whole')}, n + 1)

    # 9 · Make it … (Flip), by hand
    title, ask, items = C['flip']
    for n, (inf, key, a, b, acc) in enumerate(items):
        stem = ((a + ' ') if a else '') + '___' + ((' ' + b) if not b.startswith((',', '.', '?')) else b)
        full = stem.replace('___', acc[0]).replace(' ,', ',').strip()
        add('transform', title, ask, {'prompt': inf, 'keyword': key, 'stem': stem, 'answer': acc, 'tag': 'register',
            'note': full[0].upper() + full[1:]}, n + 1)

    # 10 · Fix it (Hunt), by hand
    for n, (s, wrong, ans, note) in enumerate(C['slips']):
        add('correct', 'Fix it', 'One part of this sentence would make an examiner stop. Tap it, then type what should go there.',
            {'sentence': s, 'wrong': wrong, 'answer': ans, 'tag': 'accuracy', 'note': note}, n + 1)

    name = {'email': 'Email', 'article': 'Article', 'review': 'Review', 'report': 'Report', 'story': 'Story'}[task]
    out = {'topic': name, 'focus': C['focus'],
           'note': 'Challenge 2 · Words for %ss: ten exercises, one per tile. Built by tools/build-words-boards-tasks.py; do not edit by hand.' % task,
           'rounds': rounds}
    p = ROOT / f'data/challenge/game-writing-{task}.json'
    p.write_text(json.dumps(out, ensure_ascii=False, indent=1) + '\n')
    from collections import Counter
    print(p.relative_to(ROOT), len(rounds), dict(Counter(r['game'] for r in rounds)))
    return 'writing-' + task


if __name__ == '__main__':
    ids = [build(t) for t in T]
    ix = ROOT / 'data/challenge/game-index.json'
    idx = json.loads(ix.read_text())
    idx['ids'] = sorted(set(idx['ids']) | set(ids))
    ix.write_text(json.dumps(idx, ensure_ascii=False, indent=1))
