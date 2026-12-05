#!/usr/bin/env python3
"""Story words (owner, 5 Dec 2026: "the stories need to focus on more words rather than sequence or paragraphs: time
expressions, adverbs, feeling adjectives, movement verbs, tenses"). The stories' own cards for the expressions Gap-fill
(skills/writing/expressions-gapfill.html?task=story): five kinds of word, each a pool of lines in which one word or
verb is missing. The lines follow the four model stories' people (Matt, Tom, Jack, Emma) and lines taken from them,
so the words keep coming back from the Samples. The missing word sits in [ ]; a line with `hint` shows the verb to put
in the right tense instead of a first letter; `alt` lists other answers that are right in that sentence. Run it again
after editing: it checks every line and writes data/writing/story-words.json. Never edit the JSON by hand."""
import json, re, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent

TIME = [
 'Matt was halfway down the street. [Meanwhile], the postman was knocking at his door.',
 'As [soon] as Emma opened the envelope, she knew something was wrong.',
 'The [moment] the phone was charged, Matt hurried to set it up.',
 'Tom waited and waited, and [eventually] the bus came round the corner.',
 'Just [then], the lights went out and the whole room fell silent.',
 'By the [time] Jack reached the station, the last train had already left.',
 'It started as a quiet afternoon, but before [long] the sky turned black.',
 'All of a [sudden], a dog jumped out from behind the wall.',
 'At that very [moment], Emma heard footsteps behind her.',
 'A few minutes [later], the message appeared again, with a photo this time.',
 'The [following] morning, everyone at school was talking about it.',
 'Jack kept running [until] he could not breathe any more.',
 '[While] Tom was looking for his keys, the taxi drove away.',
 'For weeks Matt had been waiting for one thing, and at [last] it arrived.',
 'Emma had never been so nervous. [Later] that day, she found out why.',
]
ADVERBS = [
 'When the door creaked, Emma turned round [slowly].',
 'Tom opened the box [carefully], afraid of what he might find.',
 'The street was [strangely] quiet for a Saturday afternoon.',
 '[Suddenly], the car in front stopped in the middle of the road.',
 'Jack looked [nervously] at the clock: only two minutes left.',
 '[Fortunately], someone had found his wallet and handed it in.',
 '[Unfortunately], the battery died just as Matt started to film.',
 'The old man smiled [warmly] and invited them in.',
 'Emma spoke so [quietly] that nobody heard her at first.',
 'Tom [immediately] realised he had taken the wrong bag.',
 'Matt [desperately] searched every pocket for his ticket.',
 'The rain was falling [softly] and the street was still asleep.',
 'Jack [finally] understood what the strange message meant.',
 'She closed the door [gently] so that the baby would not wake up.',
 'Matt was [completely] exhausted after the long walk home.',
]
FEELINGS = [
 'When the lights went out, Emma was [terrified] and could not move.',
 'Tom was so [relieved] to see his dog again that he burst into tears.',
 'Jack was [furious] when he discovered that someone had read his diary.',
 'After the twenty-kilometre hike, they were all completely [exhausted].',
 'Matt felt [disappointed] when the parcel turned out to be for his neighbour.',
 'Emma was [delighted] to hear that she had won the competition.',
 'Everyone was [astonished] when the shy new boy started to sing.',
 'Tom felt [embarrassed] when he realised he had called his teacher "Mum".',
 'Jack was [anxious] about the interview and hardly slept that night.',
 'Emma was [thrilled] when her favourite band replied to her message.',
 'The instructions were so unclear that Matt was totally [confused].',
 'Tom felt [ashamed] of the lie he had told his best friend.',
 'She was so [grateful] for their help that she baked them a cake.',
 'Jack was [jealous] of his brother, who always seemed to get everything.',
 'The house was empty and silent, and Emma began to feel [uneasy].',
]
MOVES = [
 ('Matt [rushed] to the door as soon as he heard the bell.', ['raced', 'ran']),
 ('Emma [crept] up the stairs so that nobody would hear her.', ['climbed']),
 ('Tom [tiptoed] past his parents\' bedroom in the dark.', []),
 ('Jack [stumbled] over a root and nearly fell into the river.', ['slipped']),
 ('The children [dashed] across the playground when the bell rang.', []),
 ('They [strolled] along the beach, enjoying the warm evening.', []),
 ('Emma [wandered] around the old town without a map.', ['walked']),
 ('Matt [sprinted] the last hundred metres and won the race.', []),
 ('Tom [crawled] under the table to look for his phone.', []),
 ('After the accident, the driver [staggered] out of the car.', []),
 ('Jack [hurried] home before the storm broke.', []),
 ('Emma [slipped] on the wet floor and dropped her tray.', []),
 ('The soldiers [marched] through the square in silence.', []),
 ('A cat [leapt] onto the window ledge and stared at them.', ['jumped']),
 ('Matt [climbed] over the fence and disappeared into the woods.', ['crept']),
]
TENSES = [  # (line with the verb group in [ ], the verb to use, other right answers)
 ('By the time Jack reached the station, the last train [had left].', 'leave', []),
 ('Emma [was walking] home when she heard a strange noise.', 'walk', []),
 ('Matt [had been waiting] for the phone for weeks before it arrived.', 'wait', []),
 ('While Tom [was looking] for his keys, the taxi drove away.', 'look', []),
 ('When she opened the door, Emma [realised] that someone had been inside.', 'realise', ['realized']),
 ('Jack was sure he [had seen] that face somewhere before.', 'see', []),
 ('Outside, rain [was falling] softly and the street was still asleep.', 'fall', []),
 ('Tom was exhausted because he [had been running] for an hour.', 'run', []),
 ('As soon as the bell rang, the children [ran] out of the classroom.', 'run', []),
 ('Emma knew that her life [would] never be the same again.', 'will', []),
 ('Matt [was about to] leave when the phone rang.', 'be about to', []),
 ('They [had never seen] such a beautiful sunset before.', 'never see', []),
 ('Jack [was sitting] on the bus when he noticed the wallet on the floor.', 'sit', []),
 ('Emma could not believe that she [had won] the competition.', 'win', []),
 ('When Tom got to the party, everyone [was dancing].', 'dance', []),
]

def check(t):
    assert t.count('[') == 1 and t.count(']') == 1, t
    assert re.search(r'\[[^\]]+\]', t), t
jobs = []
for jid, name, rows in (('time', 'Time expressions', TIME), ('adverbs', 'Adverbs', ADVERBS), ('feelings', 'Feelings', FEELINGS)):
    for t in rows: check(t)
    jobs.append({'id': jid, 'name': name, 'lines': [{'t': t} for t in rows]})
for t, alt in MOVES: check(t)
jobs.append({'id': 'moves', 'name': 'Movement verbs', 'lines': [{'t': t, 'alt': alt} if alt else {'t': t} for t, alt in MOVES]})
for t, h, alt in TENSES: check(t)
jobs.append({'id': 'tenses', 'name': 'Narrative tenses', 'lines': [dict({'t': t, 'hint': h}, **({'alt': alt} if alt else {})) for t, h, alt in TENSES]})
for j in jobs:
    assert len(j['lines']) >= 12, (j['id'], len(j['lines']))
    assert len({l['t'] for l in j['lines']}) == len(j['lines']), j['id']
json.dump({'meta': {'what': 'Story words for the expressions Gap-fill. Built by tools/build-story-words.py; never edit by hand.'}, 'jobs': jobs},
          open(ROOT / 'data/writing/story-words.json', 'w'), ensure_ascii=False, indent=1)
print(len(jobs), 'kinds,', sum(len(j['lines']) for j in jobs), 'lines')
