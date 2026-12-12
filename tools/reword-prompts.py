#!/usr/bin/env python3
"""The articles' and reviews' questions in our own words (12 Dec 2026, the last rights check before the sale).
Several read like the exam's own published prompts, and a search cannot see inside the exam PDFs to rule it out,
so each was reworded with the same content points (the answers still cover them). Every live file that holds the
old wording gets the new; generated files are rebuilt afterwards. Safe to run again."""
import os, json, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NEW = {
 # articles
 "Some people love changes, others dislike them. What about you? Which changes in your life have had a big effect on you?":
  "Have you ever been through a big change, such as a new school, a new home or a new hobby? Tell us how it affected you and whether you think change is good for us.",
 "If you could be famous for something, what would you like to be famous for? Why?":
  "Imagine you could become famous overnight. What would you choose to be famous for, and why?",
 "Which piece of technology would our lives be better without? Why?":
  "Is there a gadget or an app that you think does more harm than good? Tell us which one, and why we would be happier without it.",
 "Is there a place in your country that you think everyone should visit? Describe it and explain why others should go.":
  "Which place in your country should every visitor see at least once? Describe it and tell our readers why it is worth the trip.",
 "What advice would you give students who want to stay healthy while studying? Share your ideas.":
  "Studying can be stressful. What are your best tips for staying fit and healthy during the school year?",
}
REV = {
 'ocean-documentary': "Tell us about a TV documentary that taught you something new. What was it about, what did you learn, and would other viewers enjoy it?",
 'ed-sheeran-concert': "Have you been to a live concert recently? Write a review describing the music, the venue and the atmosphere, and say whether you would recommend it.",
 'italian-restaurant-meal': "Which restaurant has given you one of the best meals of your life? Describe the place and the food, and explain what made the meal so special.",
 'restaurant-anniversary': "Where would you take your family to celebrate a birthday or another big occasion? Review a restaurant you know, describing the place and its food, and say which occasions it suits best.",
 'surf-camp-portugal': "Have you been on a holiday where you learnt or practised a sport? Review it for us: tell us about the place, the activities and how well everything was organised.",
 'lonely-planet-spain': "Which guidebook would you recommend to someone visiting your country or city? Review it, describing what is inside, what makes it useful and how it compares with other guides.",
 'atomic-habits-book': "Is there a book that has really helped you in your everyday life? Review it, explaining what it is about, how it helped you and why others should read it.",
 'duolingo-app': "Which app on your phone could you not live without? Review it, describing what it does, why it is so useful and whether you would recommend it.",
 'film-intern': "Tell us about a film whose main character surprised you. Review the film, describing what the character did, why it was unexpected, and whether you would recommend it.",
 'stardew-valley-game': "Which video game have you found impossible to put down? Review it, describing how it is played, what it looks like and why it is so hard to stop playing.",
}
qp = os.path.join(ROOT, 'skills/writing/reviews/data/review-questions.json')
Q = json.load(open(qp, encoding='utf-8'))
for q in Q['questions']:
    if q['id'] in REV and q['question'] != REV[q['id']]:
        NEW[q['question']] = REV[q['id']]

files = [p for ext in ('json', 'html', 'js', 'py') for p in glob.glob(os.path.join(ROOT, '**', '*.' + ext), recursive=True)
         if '/archive/' not in p and '/bin/' not in p and '/node_modules/' not in p and not p.endswith('reword-prompts.py')]
hit = {}
for p in files:
    s = open(p, encoding='utf-8').read(); t = s
    for a, b in NEW.items():
        for x, y in ((a, b), (a.replace("'", "\\'"), b.replace("'", "\\'")), (json.dumps(a)[1:-1], json.dumps(b)[1:-1])):
            if x in t: t = t.replace(x, y); hit[a] = hit.get(a, 0) + 1
    if t != s: open(p, 'w', encoding='utf-8').write(t); print('changed', os.path.relpath(p, ROOT))
for a in NEW:
    print('%3d  %s' % (hit.get(a, 0), a[:60]))
