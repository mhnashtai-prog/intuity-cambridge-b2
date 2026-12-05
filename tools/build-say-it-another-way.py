#!/usr/bin/env python3
"""Say it another way (owner, 5 Dec 2026): one key word transformation per essay, written by hand from the
first sentence of its Answer A opening (data/writing/samples/essays.json), in Use of English Part 4's shape:
one KEY WORD, unchanged, and a gap of 2 to 5 words that includes it. Every acceptable answer is listed here,
so a right answer in another form is never a Not yet. Run it again after editing; it checks every item and
writes data/writing/say-it-another-way/essays.json. Never edit the JSON by hand."""
import json, re, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
# id: (key word, frame with ___ for the gap, [accepted answers, the first is the one shown])
ITEMS = {
 'life-better-today': ('DOUBT', 'There is ___ the world has changed enormously in the last hundred years.',
   ['no doubt that', 'little doubt that', 'very little doubt that', 'hardly any doubt that', 'not much doubt that']),
 'work-money-enjoyment': ('AGREE', 'Most people ___ work is an essential part of modern life.',
   ['would agree that', 'agree that', 'would probably agree that', 'tend to agree that']),
 'endangered-animals': ('RISK', 'Few people would deny that many animals are now ___ disappearing.',
   ['at serious risk of', 'at great risk of', 'at real risk of', 'at high risk of', 'seriously at risk of', 'at a serious risk of', 'at risk of']),
 'friends-vs-family': ('WITHOUT', 'Few people would deny that we cannot ___ relationships.',
   ['be happy without', 'be truly happy without', 'be really happy without', 'be completely happy without', 'live happily without']),
 'environment-pollution': ('PROBLEM', 'Nowadays, pollution has become ___.',
   ['an increasingly serious problem', 'an ever more serious problem', 'a more serious problem', 'an increasingly big problem', 'a growing problem']),
 'protect-environment': ('IMPORTANT', 'Nowadays, protecting the environment ___ ever.',
   ['is more important than', 'has become more important than', 'is becoming more important than', 'seems more important than']),
 'fashion-industry': ('INFLUENTIAL', 'Few people would deny that the fashion industry ___ modern life.',
   ['is hugely influential in', 'is extremely influential in', 'is very influential in', 'is highly influential in', 'is enormously influential in', 'is influential in']),
 'learning-languages': ('WORTH', 'Few people would deny that it is ___ another language.',
   ['worth learning to speak', 'worth being able to speak', 'worth learning how to speak', 'well worth learning to speak']),
 'learning-history': ('CENTRAL', 'Few people would deny that history ___ education.',
   ['is central to', 'is a central part of', 'is central in', 'plays a central role in', 'plays a central part in']),
 'technology-social-interaction': ('TRANSFORMED', 'Few people would deny that the way we communicate ___ technology.',
   ['has been completely transformed by', 'has been transformed by', 'has been totally transformed by', 'has been entirely transformed by']),
 'online-shopping': ('POPULAR', 'Few people would deny that online shopping ___ in recent years.',
   ['has become hugely popular', 'has become far more popular', 'has become much more popular', 'has become very popular', 'has become extremely popular', 'has become more popular', 'has grown very popular', 'has grown more popular', 'has become so popular', 'has become increasingly popular']),
 'sports-money': ('PAID', 'Few people would deny that top athletes ___ money.',
   ['are paid enormous amounts of', 'are paid huge amounts of', 'are paid large amounts of', 'get paid enormous amounts of', 'get paid huge amounts of', 'are paid vast amounts of', 'are paid a lot of', 'get paid a lot of']),
 'self-employment': ('CHOOSING', 'Few people would deny that more and more people ___ for themselves.',
   ['are choosing to work', 'have been choosing to work', 'are now choosing to work']),
 'advertising-society': ('ESCAPE', 'Few people would deny that it is ___ advertising in modern life.',
   ['impossible to escape', 'almost impossible to escape', 'nearly impossible to escape', 'hard to escape', 'very hard to escape', 'difficult to escape', 'very difficult to escape', 'almost impossible to escape from', 'impossible to escape from']),
 'helping-others': ('RELY', 'Few people would deny that strong communities ___ helping each other.',
   ['rely on people', 'rely on their members', 'rely on everyone', 'rely on residents', 'rely on neighbours', 'rely on local people']),
 'school-sports': ('ROLE', 'Few people would deny that physical education ___ school life.',
   ['plays an important role in', 'plays a key role in', 'plays a major role in', 'plays a vital role in', 'plays a big role in', 'has an important role in', 'has a key role in', 'plays a significant role in', 'plays an essential role in']),
 'advertising-children': ('EXPOSED', 'Few people would deny that children ___ of adverts every day.',
   ['are exposed to hundreds', 'are exposed to thousands', 'are exposed to dozens', 'are exposed to lots', 'are exposed to a lot', 'are exposed to plenty', 'are exposed to huge numbers', 'are exposed to large numbers']),
 'family-size': ('EFFECT', 'Few people would deny that the size of a family ___ how children grow up.',
   ['has an effect on', 'has a big effect on', 'has a great effect on', 'has a strong effect on', 'has a real effect on', 'has a huge effect on', 'has a major effect on', 'has a significant effect on', 'has an important effect on']),
 'technology-future': ('QUICKLY', 'Nowadays, technology ___ ever before.',
   ['is changing more quickly than', 'changes more quickly than', 'is developing more quickly than', 'is moving more quickly than']),
 'gap-year': ('TAKING', 'Few people would deny that more and more school leavers ___ year.',
   ['are taking a gap', 'have been taking a gap', 'are now taking a gap']),
 'childhood-obesity': ('CONCERN', "Nowadays, young people's health is ___.",
   ['an increasingly serious concern', 'a growing concern', 'an increasing concern', 'a serious concern', 'a cause for concern', 'a growing cause for concern', 'a matter of growing concern', 'a cause of growing concern', 'a real concern']),
 'social-media-addiction': ('SPEND', 'Nowadays, the amount of time young people ___ has become a serious issue.',
   ['spend on screens', 'spend looking at screens', 'spend in front of screens', 'spend on their screens', 'spend on their phones', 'spend online', 'spend on social media']),
 'work-from-home': ('MORE', 'Few people would deny that working from home is ___ in many jobs.',
   ['more common than before', 'more common than ever', 'more common than it was', 'much more common than before', 'far more common than before', 'more common nowadays', 'more common now']),
 'electric-cars': ('SEE', 'Nowadays, it is common ___ in many cities.',
   ['to see electric cars', 'to see an electric car', 'to see electric vehicles']),
 'online-learning': ('NUMBER', 'Few people would deny that ___ people learning online has grown rapidly in recent years.',
   ['the number of', 'the total number of']),
 'pets-wellbeing': ('MILLIONS', 'Few people would deny that ___ a pet.',
   ['millions of families have', 'millions of families own', 'millions of families keep', 'millions of homes have', 'millions of households have']),
}
def first_sentence(p):
    p = p.replace('«', '').replace('»', '')
    return re.split(r'(?<=[.!?])\s+', p)[0]
src = json.load(open(ROOT / 'data/writing/samples/essays.json'))
out = {}
for t in src['texts']:
    v = next(x for x in t['versions'] if x['label'].lower() == 'guided')
    k = ITEMS.get(t['id']); assert k, 'no item for ' + t['id']
    key, frame, acc = k
    assert frame.count('___') == 1, t['id']
    for a in acc:
        n = len(a.split()); assert 2 <= n <= 5, (t['id'], a, n)
        assert re.search(r'\b' + key.lower() + r'\b', a.lower()), (t['id'], a)
    pre, post = frame.split('___')
    out[t['id']] = {'from': first_sentence(v['paras'][0][1]), 'key': key, 'pre': pre.strip(), 'post': post.strip(), 'accept': acc}
assert set(out) == set(ITEMS), set(ITEMS) - set(out)
d = ROOT / 'data/writing/say-it-another-way'; d.mkdir(parents=True, exist_ok=True)
json.dump({'meta': {'what': 'Say it another way: one key word transformation per essay, from its Answer A opening. Built by tools/build-say-it-another-way.py.'}, 'items': out},
          open(d / 'essays.json', 'w'), ensure_ascii=False, indent=1)
print(len(out), 'items')
