#!/usr/bin/env python3
"""Say it another way (owner, 5 Dec 2026): one key word transformation per text, written by hand from the
first sentence of its Answer A opening (data/writing/samples/<task>.json; an email's greeting left out), in Use of English Part 4's shape:
one KEY WORD, unchanged, and a gap of 2 to 5 words that includes it. Every acceptable answer is listed here,
so a right answer in another form is never a Not yet. Run it again after editing; it checks every item and
writes data/writing/say-it-another-way/essays.json. Never edit the JSON by hand."""
import json, re, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
# id: (key word, frame with ___ for the gap, [accepted answers, the first is the one shown])
ESSAYS = {
 'life-better-today': ('DOUBT', 'There is ___ the world has changed enormously in the last hundred years.',
   ['no doubt that', 'little doubt that', 'very little doubt that', 'hardly any doubt that', 'not much doubt that']),
 'school-uniform': ('DIVIDE', 'Few people would deny that school uniforms ___ teenagers.',
   ['divide opinion among', 'divide opinions among', 'divide opinion amongst']),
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
 'phones-school': ('ROLE', "Few people would deny that mobile phones ___ every teenager's life.",
   ['play a big role in', 'play an important role in', 'play a huge role in', 'play a major role in', 'play a key role in', 'play a central role in', 'play a vital role in', 'play a large role in']),
 'city-countryside': ('EFFECT', 'Few people would deny that where you grow up ___ who you become.',
   ['has an effect on', 'has a big effect on', 'has a great effect on', 'has a strong effect on', 'has a huge effect on', 'has a real effect on', 'has an important effect on']),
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
 'part-time-jobs': ('KEEN', 'Few people would deny that many teenagers ___ some money of their own.',
   ['are keen to earn', 'are keen to have', 'are very keen to earn', 'are really keen to earn', 'would be keen to earn']),
 'childhood-obesity': ('CONCERN', "Nowadays, young people's health is ___.",
   ['an increasingly serious concern', 'a growing concern', 'an increasing concern', 'a serious concern', 'a cause for concern', 'a growing cause for concern', 'a matter of growing concern', 'a cause of growing concern', 'a real concern']),
 'social-media-addiction': ('SPEND', 'Nowadays, the amount of time young people ___ has become a serious issue.',
   ['spend on screens', 'spend looking at screens', 'spend in front of screens', 'spend on their screens', 'spend on their phones', 'spend online', 'spend on social media']),
 'homework': ('LIKED', 'Few people would deny that homework is ___ parts of school life.',
   ['one of the least liked', 'among the least liked']),
 'electric-cars': ('SEE', 'Nowadays, it is common ___ in many cities.',
   ['to see electric cars', 'to see an electric car', 'to see electric vehicles']),
 'online-learning': ('NUMBER', 'Few people would deny that ___ people learning online has grown rapidly in recent years.',
   ['the number of', 'the total number of']),
 'pets-wellbeing': ('MILLIONS', 'Few people would deny that ___ a pet.',
   ['millions of families have', 'millions of families own', 'millions of families keep', 'millions of homes have', 'millions of households have']),
}

EMAILS = {
 'formal-email-1': ('INTERESTED', 'I am writing because I ___ for the position of weekend receptionist advertised on your website.',
   ['am interested in applying', 'am very interested in applying', 'would be interested in applying', 'am really interested in applying']),
 'formal-email-2': ('INFORMATION', "I am contacting you because I would like ___ the intensive English course advertised on your school's website.",
   ['some information about', 'more information about', 'further information about', 'information about', 'some more information about', 'some further information about', 'information on', 'more information on']),
 'formal-email-3': ('SATISFIED', 'I am writing because I ___ my recent stay at your hotel from 3 to 6 July.',
   ['was not satisfied with', 'was far from satisfied with', 'was not fully satisfied with', 'was not completely satisfied with', 'was not very satisfied with', 'was not entirely satisfied with']),
 'informal-email-1': ('DELIGHTED', 'I just heard your amazing news — I ___ you!',
   ['am so delighted for', 'am delighted for', 'am really delighted for', 'am absolutely delighted for', 'am so delighted with']),
 'informal-email-2': ('UNLESS', "Guess what — I'm having a party for my birthday, and it won't be the same ___ there!",
   ['unless you are']),
 'informal-email-3': ('SORRY', 'I am ___ your exhibition on Friday.',
   ['so sorry for missing', 'really sorry for missing', 'very sorry for missing', 'so sorry I missed', 'really sorry I missed', 'very sorry I missed', 'sorry for missing', 'sorry I missed', 'terribly sorry for missing', 'so sorry that I missed', 'sorry about missing', 'so sorry about missing', 'really sorry about missing']),
 'informal-email-4': ('PLEASED', "I got your message about studying abroad, and I am ___ me how you're feeling.",
   ['so pleased you told', 'really pleased you told', 'very pleased you told', 'so pleased that you told', 'pleased you told', 'really pleased that you told', 'pleased that you told']),
 'informal-email-5': ('TIME', "It's ___ that day trip to Sintra we keep talking about!",
   ['time we arranged', 'about time we arranged', 'high time we arranged', 'time to arrange', 'about time to arrange', 'time for us to arrange', 'finally time to arrange', 'time we finally arranged', 'about time we finally arranged']),
}
REVIEWS = {
 'ocean-documentary': ('EASY', 'Choosing a documentary ___; however, Our Oceans is certainly an option worth considering.',
   ['is not always easy', 'is not easy', 'is never easy', 'is rarely easy', 'is not very easy', 'is not an easy task', 'is not an easy job', 'is not always an easy']),
 'ed-sheeran-concert': ('SO', 'When it comes to choosing a concert, there are ___ it can be overwhelming.',
   ['so many options that', 'so many choices that', 'so many options', 'so many choices', 'so many concerts that', 'so many concerts']),
 'italian-restaurant-meal': ('SEARCH', 'If you are ___ authentic Italian food, then Bella Napoli could be the perfect option for you.',
   ['in search of']),
 'restaurant-anniversary': ('DIFFICULT', 'It can be ___ a restaurant for a special occasion; however, The Garden Restaurant is certainly an option worth considering.',
   ['really difficult to choose', 'difficult to choose', 'very difficult to choose', 'quite difficult to choose', 'rather difficult to choose', 'extremely difficult to choose', 'difficult to pick', 'really difficult to pick', 'very difficult to pick', 'difficult to find', 'really difficult to find']),
 'surf-camp-portugal': ('IDEAL', 'If you are looking for a surf camp, then Surf Camp Portugal ___ you.',
   ['could be ideal for', 'might be ideal for', 'may be ideal for', 'is ideal for', 'would be ideal for', 'could be just ideal for']),
 'lonely-planet-spain': ('DEFINITELY', 'Choosing a guidebook can be a real challenge; however, Lonely Planet Spain ___ considering.',
   ['is definitely worth', 'is definitely an option worth', 'is definitely well worth', 'is definitely one worth']),
 'atomic-habits-book': ('WIDE', 'When it comes to self-help books, there is ___ that it can be overwhelming.',
   ['such a wide choice', 'such a wide range', 'such a wide variety', 'such a wide selection']),
 'duolingo-app': ('HAPPEN', 'If you ___ looking for a language app, then Duolingo could be the perfect option for you.',
   ['happen to be', 'should happen to be']),
 'film-intern': ('ONLY', 'Choosing a film that is ___ but also thoughtful can be a real challenge; however, The Intern is certainly an option worth considering.',
   ['not only entertaining']),
 'stardew-valley-game': ('CHOICE', 'When it comes to video games, ___ can be overwhelming.',
   ['the choice available', 'the amount of choice', 'the choice on offer', 'the range of choice', 'the huge choice', 'the sheer choice', 'the choice', 'the wide choice', 'the enormous choice', 'the amount of choice available']),
}
REPORTS = {
 'school-facilities': ('INTENDED', 'This report ___ describe and evaluate the current school facilities and to suggest possible improvements.',
   ['is intended to']),
 'exchange-programme': ('AIMS', 'This report ___ the two-week exchange programme in Spain and to recommend whether it should continue.',
   ['aims to examine', 'aims to look at', 'aims to assess', 'aims to evaluate', 'aims to review', 'aims to describe']),
 'sports-facilities': ('PURPOSE', 'The ___ to assess the local sports centre and to suggest improvements for young users.',
   ['purpose of this report is', 'main purpose of the report', 'purpose of the report is']),
 'school-trip': ('SUMMARISE', 'This report aims ___ school trip and to suggest improvements for future visits.',
   ['to summarise the recent', 'to summarise our recent', 'to summarise the latest', 'to summarise the last']),
 'library-services': ('ASSESSMENT', 'The main objective of this report is ___ the current library services and to suggest improvements.',
   ['to give an assessment of', 'to provide an assessment of', 'to make an assessment of', 'to present an assessment of', 'to offer an assessment of', 'an assessment of']),
 'work-experience': ('WORTH', 'The aim of this report is to describe and evaluate my recent work experience placement and to recommend whether it is ___.',
   ['worth continuing', 'worth continuing with', 'worth keeping', 'worth carrying on', 'worth keeping going', 'worth continuing it']),
 'cafeteria-services': ('LOOK', 'The purpose of this report is ___ the school cafeteria and to suggest improvements.',
   ['to look at', 'to take a look at', 'to have a look at', 'to look closely at', 'to look carefully at']),
 'environmental-initiative': ('OVERVIEW', 'The aim of this report is ___ the recent school environmental initiative and to recommend whether similar projects should be organised.',
   ['to give an overview of', 'to provide an overview of', 'to present an overview of', 'to offer an overview of', 'an overview of']),
 'youth-club': ('HOW', 'The main objective of this report is to assess ___ the local youth club is and to suggest improvements.',
   ['how good', 'how well run', 'how successful', 'how effective', 'how useful', 'how well organised']),
 'language-course': ('EVALUATION', 'The aim of this report is to describe ___ the summer language course and to suggest improvements for future programmes.',
   ['and give an evaluation of', 'and provide an evaluation of', 'and make an evaluation of', 'and offer an evaluation of', 'and present an evaluation of']),
}

ARTICLES = {
 'changes': ('WONDERED', 'Who has never ___ life would be after a big change?',
   ['wondered how different', 'wondered just how different', 'wondered how very different']),
 'famous': ('IMPORTANT', 'Why do so many people think fame ___?',
   ['is so important', 'is that important', 'is really important', 'is such an important thing', 'is so very important']),
 'technology': ('ROLE', "It's hard to deny that technology ___ our lives.",
   ['plays a huge role in', 'plays a big role in', 'plays a major role in', 'plays an important role in', 'plays a vital role in', 'plays a key role in', 'has a huge role in', 'plays an enormous role in']),
 'place': ('RETURN', 'Why do people ___ some places again and again?',
   ['return to', 'always return to', 'want to return to', 'choose to return to', 'keep wanting to return to']),
 'health': ('HARD', 'Why is it ___ so many students to stay healthy?',
   ['so hard for', 'really hard for', 'that hard for', 'so very hard for']),
 # 12 Dec 2026: the three articles of tools/article-bank.py
 'friend': ('ASKED', 'Who has never ___ what makes a real friend?',
   ['asked themselves', 'asked himself or herself', 'asked themself']),
 'school-day': ('FORWARD', 'Why do so few students ___ Monday mornings?',
   ['look forward to', 'really look forward to', 'ever look forward to']),
 'music': ('MOOD', 'Who has never ___ after listening to a favourite song?',
   ['been in a better mood', 'felt in a better mood', 'got into a better mood', 'been in a good mood']),
}

def first_sentence(p):
    p = p.replace('«', '').replace('»', '')
    return re.split(r'(?<=[.!?])\s+', p)[0]
GREET = re.compile(r'^(Dear [^,]+|Hi [^,]+|Hello [^,]+|Hey [^,]+),\s*')
d = ROOT / 'data/writing/say-it-another-way'; d.mkdir(parents=True, exist_ok=True)
for task, ITEMS in (('essays', ESSAYS), ('emails', EMAILS), ('reviews', REVIEWS), ('reports', REPORTS), ('articles', ARTICLES)):
    src = json.load(open(ROOT / 'data/writing/samples' / (task + '.json')))
    out = {}
    for t in src['texts']:
        v = next(x for x in t['versions'] if x['label'].lower() == 'guided')
        k = ITEMS.get(t['id']); assert k, task + ': no item for ' + t['id']
        key, frame, acc = k
        assert frame.count('___') == 1, t['id']
        for a in acc:
            n = len(a.split()); assert 2 <= n <= 5, (t['id'], a, n)
            assert re.search(r'\b' + key.lower() + r'\b', a.lower()), (t['id'], a)
        pre, post = frame.split('___')
        out[t['id']] = {'from': first_sentence(GREET.sub('', v['paras'][0][1].replace('«', '').replace('»', ''))), 'key': key, 'pre': pre.strip(), 'post': post.strip(), 'accept': acc}
    assert set(out) == set(ITEMS), set(ITEMS) - set(out)
    json.dump({'meta': {'what': 'Say it another way: one key word transformation per ' + task[:-1] + ', from its Answer A opening. Built by tools/build-say-it-another-way.py.'}, 'items': out},
              open(d / (task + '.json'), 'w'), ensure_ascii=False, indent=1)
    print(task, len(out), 'items')
