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



# ── more by hand (owner, 5 Dec 2026: "the target is always no repeat and variety and challenge is the aim"):
#    twelve of each hand-written exercise a task, so a pupil plays many boards before one comes back ──
MORE = {
 'email': dict(
  choose=[
   ('Yours ___, (you began: Dear Ms Lopes)', 'sincerely', ['faithfully', 'truly', 'kindly'], 'Dear + a name → Yours sincerely.'),
   ('I am writing ___ response to your advertisement.', 'in', ['as', 'for', 'on'], 'In response to …'),
   ('I would be ___ if you could send me a timetable.', 'grateful', ['thankful', 'pleased', 'glad'], 'I would be grateful if you could …'),
   ('Please do not ___ to contact me if you need more information.', 'hesitate', ['doubt', 'wait', 'delay'], 'Please do not hesitate to contact me.'),
   ('I am ___ to hear that you are moving to Lisbon!', 'thrilled', ['thrilling', 'excite', 'exciting'], 'Thrilled is how you feel; thrilling is what thrills you.'),
   ('I am writing to ___ about the service I received.', 'complain', ['claim', 'reclaim', 'protest'], 'Complain about. From Portuguese: reclamar is complain, never reclaim.')],
  order=[['how about dinner', 'at that Italian place', 'you love,', 'and then meeting the others afterwards?'],
         ['you must be', 'over the moon,', 'and I want to hear', 'every detail'],
         ['in addition,', 'I am particularly interested', 'in the accommodation', 'you offer'],
         ['my train was cancelled', 'at the last minute,', "and the next one wasn't", 'for another two hours'],
         ["don't be too hard", 'on yourself', 'if you need', 'a quiet evening or two'],
         ['over the past year,', 'I have gained valuable experience', 'in dealing', 'with the public']],
  flip=[
   ('Please send me the details.', 'COULD', 'I would be grateful if', 'the details.', ['you could send me', 'you could send']),
   ('Sorry about the delay.', 'APOLOGISE', 'I', 'the delay.', ['apologise for', 'would like to apologise for', 'must apologise for']),
   ("Here's my CV.", 'ATTACHED', 'Please find', '.', ['attached my CV', 'my CV attached', 'my CV attached to this email']),
   ("I'm writing because of your ad.", 'RESPONSE', 'I am writing', 'your advertisement.', ['in response to']),
   ('Tell me if you need anything else.', 'HESITATE', 'Please', 'contact me if you need anything else.', ["do not hesitate to", "don't hesitate to"]),
   ('I want my money back.', 'REFUND', 'I would like', '.', ['a refund', 'a full refund', 'to request a refund', 'to ask for a refund'])],
  slips=[
   ('Dear Sir or Madam, … Yours sincerely, Ana Costa', 'sincerely', ['faithfully'], 'Dear Sir or Madam ends with Yours faithfully; sincerely goes with a name.'),
   ('I am looking forward to meet you next week.', 'meet', ['meeting'], 'Looking forward to + -ing.'),
   ('I have attached my CV, as you asked me.', 'asked me', ['asked', 'requested'], 'As you asked: no me after it.'),
   ('Please, could you send me the timetable?', 'Please,', ['Could', 'Please'], 'Please opens a polite request without a comma, or sits after could: Could you please …'),
   ('I am writing to complain about the bad attendance at the hotel.', 'attendance', ['service'], 'From Portuguese: atendimento is service; attendance is who turns up.'),
   ('I hope you are fine and your family too.', 'fine and your family too', ['well and that your family is too', 'well, and your family too'], 'I hope you and your family are well.')]),
 'article': dict(
  choose=[
   ('Have you ever ___ what life was like before the internet?', 'wondered', ['asked', 'questioned', 'doubted'], 'Have you ever wondered …?'),
   ('It is ___ believed that breakfast is the most important meal.', 'widely', ['largely', 'broadly', 'wide'], 'It is widely believed that …'),
   ('___ said that, there are some drawbacks.', 'Having', ['Being', 'Saying', 'Getting'], 'Having said that, …'),
   ("You'd be ___ to find anyone who doesn't own a phone.", 'hard-pressed', ['hard-pushed', 'hardly', 'hard'], "You'd be hard-pressed to find …"),
   ('Take my brother, for ___ .', 'example', ['case', 'sample', 'model'], 'Take …, for example.'),
   ('So, next ___ you feel tired, go for a walk.', 'time', ['moment', 'once', 'day'], 'Next time you …, …')],
  order=[["it's hard to deny", 'that technology', 'plays a huge part', 'in our lives'],
         ['staying up late to study', 'may seem useful,', 'but a tired brain', 'remembers very little'],
         ['going to bed', 'at the same time each night', 'helps you feel fresh', 'for the next day'],
         ['if I could be famous', 'for anything,', 'it would be', 'a scientific discovery'],
         ['why do so many people', 'attach', 'such importance', 'to fame?'],
         ['in short,', "there's something truly unforgettable", 'about a place that makes', 'history feel completely alive']],
  flip=[
   ('Many people think breakfast matters most.', 'WIDELY', 'It', 'breakfast matters most.', ['is widely believed that', 'is widely thought that']),
   ('Do you ever think about where your food comes from?', 'WONDERED', 'Have', 'where your food comes from?', ['you ever wondered']),
   ('My cousin is a good example.', 'TAKE', '', ', for example.', ['Take my cousin']),
   ('Nearly everyone has a phone.', 'HARD-PRESSED', "You'd be", "someone without a phone.", ['hard-pressed to find']),
   ('So, in conclusion, give it a try.', 'WHY', '', 'give it a try?', ['So why not', 'Why not']),
   ('There is a bad side too.', 'DOWNSIDE', 'There is', 'too.', ['a downside', 'a downside to it'])],
  slips=[
   ('Nowadays, the most of teenagers have a smartphone.', 'the most of', ['most'], 'Most teenagers, with no the and no of.'),
   ('It depends of how much time you have.', 'of', ['on'], 'From Portuguese "depende de": it depends on.'),
   ('People is spending more time online than ever.', 'is', ['are'], 'People is plural: people are.'),
   ('Doing sport makes you feeling better.', 'feeling', ['feel'], 'Make + person + bare verb: makes you feel.'),
   ('I am agree that phones can be useful.', 'am agree', ['agree'], 'From Portuguese "estou de acordo": I agree, never I am agree.'),
   ('Everybody have their own way of relaxing.', 'have', ['has'], 'Everybody is singular: everybody has.')]),
 'review': dict(
  choose=[
   ('The film is ___ the hype.', 'worth', ['worthy', 'value', 'valuable'], 'Worth the hype: worth + noun.'),
   ('The plot is ___ predictable, but the acting saves it.', 'rather', ['quite a', 'very much', 'much'], 'Rather predictable: rather + adjective.'),
   ('The first thing that ___ out is the photography.', 'stands', ['comes', 'goes', 'sticks'], 'The first thing that stands out is …'),
   ('It was a ___ disappointing ending.', 'slightly', ['lightly', 'slight', 'little'], 'Slightly + adjective.'),
   ('The staff were ___ helpful.', 'extremely', ['extreme', 'extremly', 'excessive'], 'Extremely + adjective.'),
   ('If you are ___ about history, this is the place for you.', 'passionate', ['passioned', 'passion', 'passionating'], 'Passionate about …')],
  order=[['another aspect', 'worth mentioning', 'is that lessons', 'take place in small groups'],
         ['the first thing', 'that stands out', 'is its utterly captivating', 'underwater photography'],
         ['I guarantee', 'that it will make', 'your trip', 'far richer'],
         ['when it comes to choosing', 'a self-help book,', 'the number of options', 'can be overwhelming'],
         ['what strikes you immediately', 'is that he performs alone,', 'with just his guitar', 'and a loop pedal'],
         ['the short sections', 'on local customs', 'helped me avoid', 'some embarrassing mistakes']],
  flip=[
   ('It was worth the money.', 'WORTH', 'It was', '.', ['worth every cent', 'worth every penny', 'well worth the money', 'worth the money']),
   ('The plot was a bit boring.', 'RATHER', 'The plot was', '.', ['rather dull', 'rather boring', 'rather slow', 'rather predictable']),
   ('Some things were not great.', 'DRAWBACKS', 'It had', '.', ['a few drawbacks', 'some drawbacks', 'its drawbacks']),
   ('The photos are amazing at first sight.', 'STANDS', 'The first thing that', 'is the photography.', ['stands out']),
   ('I liked it more than I thought I would.', 'EXCEEDED', 'It', '.', ['exceeded my expectations', 'exceeded all my expectations']),
   ('If you like music, go!', 'MISS', 'If you like music, do not', '.', ['miss it', "miss this"])],
  slips=[
   ('The film was very interesting and very excited.', 'excited', ['exciting'], 'Exciting is what the film is; excited is how you feel.'),
   ('I advise you to not miss it.', 'to not miss', ['not to miss'], 'Advise someone not to …'),
   ('The actors were very good, specially the main character.', 'specially', ['especially'], 'Especially = above all.'),
   ('It is a film that you will enjoy it.', 'enjoy it', ['enjoy'], 'That already stands for the film: you will enjoy.'),
   ('The museum has many informations about local history.', 'informations', ['information'], 'Information has no plural.'),
   ('I went to the concert with my friends last saturday.', 'saturday', ['Saturday'], 'Days of the week take a capital in English.')]),
 'report': dict(
  choose=[
   ('The information was ___ through a questionnaire.', 'collected', ['picked', 'taken', 'caught'], 'The information was collected through …'),
   ('One ___ aspect worth noting is the friendly staff.', 'positive', ['positively', 'positivity', 'possible'], 'One positive aspect worth noting is …'),
   ('Less ___, however, was the noise.', 'satisfactory', ['satisfied', 'satisfying', 'satisfaction'], 'Less satisfactory, however, was …'),
   ('The ___ majority of students agreed.', 'vast', ['great big', 'huge big', 'large big'], 'The vast majority of …'),
   ('It is ___ that the club opens earlier.', 'recommended', ['recommendable', 'recommending', 'recommend'], 'It is recommended that …'),
   ('Overall, the trip was a ___ success.', 'considerable', ['considerate', 'considering', 'consider'], 'Considerable = large; considerate = kind to others.')],
  order=[['one major concern', 'expressed was that', 'some recycling bins', 'were not emptied regularly'],
         ['this is mainly due', 'to the fact that', 'there are not enough staff', 'to supervise longer hours'],
         ['it was generally agreed', 'that the school offers', 'a pleasant', 'learning environment'],
         ['the information was collected', 'through a questionnaire', 'conducted among', 'over 200 students'],
         ['there was a broad consensus', 'that it provides a safe place', 'for teenagers to meet', 'after school'],
         ['as a result,', 'motivation fell', 'slightly', 'during the second week']],
  flip=[
   ('We asked 200 students.', 'CONDUCTED', 'A survey was', 'among 200 students.', ['conducted']),
   ('Almost all students liked it.', 'MAJORITY', 'The', 'students liked it.', ['vast majority of', 'great majority of', 'majority of']),
   ('The noise was not so good.', 'SATISFACTORY', 'Less', ', however, was the noise.', ['satisfactory']),
   ('I suggest opening earlier.', 'RECOMMENDED', 'It is', 'the club opens earlier.', ['recommended that']),
   ('This report looks at the canteen.', 'PURPOSE', 'The', 'assess the canteen.', ['purpose of this report is to', 'purpose of the report is to']),
   ('The good thing is the staff are kind.', 'NOTING', 'One positive aspect', 'the staff are kind.', ['worth noting is that', 'worth noting is'])],
  slips=[
   ('The majority of students was satisfied.', 'was', ['were'], 'The majority of students: plural verb, were.'),
   ('I recommend to open the library earlier.', 'to open', ['opening', 'that the library opens'], 'Recommend + -ing, or recommend that …'),
   ('Students complained for the noise.', 'for', ['about'], 'Complain about.'),
   ('The canteen should offer more healthy food options and cheaper.', 'and cheaper', ['at lower prices', 'and lower prices'], 'Keep the list parallel: healthier options at lower prices.'),
   ('In conclusion, I think that the club is a good idea, in my opinion.', 'in my opinion', ['I think', 'In conclusion'], 'I think and in my opinion say the same: keep one.'),
   ('A survey was realised among 200 students.', 'realised', ['conducted', 'carried out'], 'From Portuguese "realizar": conduct or carry out a survey; realise means notice.')]),
 'story': dict(
  choose=[
   ('As soon as she opened the door, she ___ that something was wrong.', 'realised', ['realized it', 'noticed it', 'realising'], 'Realised that …'),
   ('Hardly ___ he left when it began to rain.', 'had', ['did', 'was', 'has'], 'Hardly had he … when …'),
   ('Her heart was ___ as she opened the letter.', 'pounding', ['pounded', 'punching', 'hammered'], 'Her heart was pounding.'),
   ('He was ___ to the spot, unable to move.', 'frozen', ['freezed', 'freezing', 'froze'], 'Frozen to the spot.'),
   ('Moments ___, the lights went out.', 'later', ['after', 'afterwards', 'before'], 'Moments later, …'),
   ('In the ___, they found the way home.', 'end', ['final', 'finish', 'last'], 'In the end = finally. At the end of = at the last part of.')],
  order=[['as the plane climbed', 'into the clouds,', 'Emma pretended', 'to look at her phone'],
         ['three rows ahead,', 'waving wildly,', 'sat her grandmother,', 'whom she had not seen for five years'],
         ['to his surprise,', 'the sender seemed friendly,', 'so Matt', 'replied'],
         ['after a while,', 'every movement', 'felt easier', 'than the last'],
         ['when he saw the postman', 'coming up to his door,', 'Matt ran', 'to open it'],
         ['she had never flown alone before,', 'and as she found her seat,', 'she could hear', 'her own heartbeat']],
  flip=[
   ('She was very scared and could not move.', 'FROZEN', 'She was', 'with fear.', ['frozen to the spot', 'frozen']),
   ('A few seconds after that, the lights went out.', 'MOMENTS', '', ', the lights went out.', ['Moments later']),
   ('Finally, they found the way home.', 'END', '', ', they found the way home.', ['In the end']),
   ('He left, and immediately it began to rain.', 'HARDLY', '', 'when it began to rain.', ['Hardly had he left']),
   ('Her heart was beating fast.', 'POUNDING', 'Her heart was', '.', ['pounding']),
   ('She suddenly understood that she was lost.', 'DAWNED', 'It', 'she was lost.', ['suddenly dawned on her that', 'dawned on her that'])],
  slips=[
   ('Yesterday I have seen a strange man in the park.', 'have seen', ['saw'], 'A finished time (yesterday) takes the past simple: saw.'),
   ('He was so nervous that he couldn’t to speak.', 'to speak', ['speak'], "Could + bare verb: couldn't speak."),
   ('When we arrived to the station, it was dark.', 'to', ['at'], 'Arrive at a place (in a city or country).'),
   ('She remembered that she forgot her keys.', 'forgot', ['had forgotten'], 'The earlier past: she had forgotten.'),
   ('Hardly had he left than it began to rain.', 'than', ['when'], 'Hardly … when; No sooner … than.'),
   ('I was very boring on the long journey.', 'boring', ['bored'], 'Bored is how you feel.')]),
}
for _t, _m in MORE.items():
    T[_t]['choose'] += _m['choose']; T[_t]['order'] += _m['order']; T[_t]['slips'] += _m['slips']
    _f = T[_t]['flip']; T[_t]['flip'] = (_f[0], _f[1], _f[2] + _m['flip'])

# other words with the same first letter that make the phrase just as good (never a Not yet for them)
ALSO = {'great': ['good']}


def build(task):
    random.seed('words-' + task)
    B, C = bank(task), T[task]
    rounds = []

    seenk = set()
    def add(game, title, ask, r, n):
        k = game + json.dumps(r, sort_keys=True, ensure_ascii=False)
        if k in seenk: return   # never the same round twice
        seenk.add(k); rounds.append(dict(game=game, title=title, ask=ask, id='gw%s-%s-%02d' % (task[:2], game, n), **r))

    # 1 · Either or (Swipe)
    left, right, (lt, lk), (rt, rk), lwhy, rwhy, ask = C['either']
    L, R = body_lines(lt, lk), body_lines(rt, rk)
    if lt == 'email': L, R = body_lines('email', 'Informal'), body_lines('email', 'Formal')
    random.shuffle(L); random.shuffle(R)
    li, ri = iter(L * 3), iter(R * 3)
    for n in range(12):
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
        for _ in range(3 if len(ps) >= 4 else 2):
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
    for n in range(12):
        random.shuffle(halves); pick = []
        for h in halves:
            if len(pick) < 4 and all(h[0] != p[0] and h[1].split()[0] != p[1].split()[0] for p in pick): pick.append(h)
        add('match', 'Match', 'Each phrase is split in two. Pick up a peg, then tap the half it belongs to.',
            {'prompt': 'Put the halves back together.', 'pairs': [list(p) for p in pick], 'tag': 'fixed phrases',
             'note': 'These phrases never change their words: learn them whole.'}, n + 1)

    # 4 · Sort: three of the task's jobs, two phrases each
    bins, jobs = C['sort']
    for n in range(12):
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
        if job not in PAIR or n >= 12: continue
        near = [clean(p['t']) for p in ALLJOB.get(PAIR[job], []) if clean(p['t']) not in {clean(q['t']) for q in ps}]
        for p in ps:
            if p['t'].startswith('…'): continue
            same = [q for q in ps if q is not p and q.get('g') == p.get('g') and not q['t'].startswith('…')]
            if not same or len(near) < 3 or n >= 12: continue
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
    for n, p in enumerate(gp[:16]):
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
