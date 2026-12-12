# Three more articles (12 Dec 2026), so the bank holds eight. The owner: "8 will be enough". Each is a magazine
# article task in our own words, for teenagers, with Answer A (guided: five blocks, the article model cards' phrases)
# and Answer B (default: four blocks, each tagged with the card move it uses). Good and Excellent are in
# tools/article-bands.py. tools/add-articles.py writes these into article-questions.json, article-samples.json and
# the question page's own list (article-question.html QUESTIONS).

PRINT = 'The best articles will be printed next month.'
A = []


def topic(function, move, span, frame, conf=0.9):
    return {'function': function, 'move': move, 'span': span, 'frame': frame, 'confidence': conf}


A.append(dict(
    id='friend', title='A true friend', wtopic='People', category='personal', type='Personal / Descriptive',
    question='What makes someone a really good friend? Tell us about a friend who matters to you, and explain why.',
    guided=[
        ('Opening', ["Who has never wondered what makes a real friend?", "We all have lots of people we chat to online, but only a few we can truly count on.", "For me, one of those people is my best friend, Inês."]),
        ('Development 1', ["I'll never forget the time when I broke my arm two days before a school trip.", "Inês stayed at home with me instead of going, and we watched films all weekend."]),
        ('Development 2', ["What makes her so special is that she always tells me the truth.", "When I wrote a terrible song for a talent show, she told me kindly that it needed work, and then she helped me fix it.", "As a result, we came second."]),
        ('Development 3', ["For me personally, the best thing about a true friend is that you can be yourself.", "With Inês, I never have to pretend to be cooler or cleverer than I am.", "That is why our friendship has lasted since we were six."]),
        ('Closing', ["In short, there's something truly unforgettable about a friend who stays when things go wrong.", "Whether you have one close friend or many, there's no denying that real friendship leaves a lasting impression."]),
    ],
    default=[
        ('Opening', ["What is it about some friends that makes them stay in our lives for ever?", "Most of us have hundreds of contacts on our phones, but when something goes wrong, only one or two names come to mind.", "For me, that name is Inês."],
         topic('opening/question', 'opening', 'What is it about', 'What is it about … that draws people to …')),
        ('Development 1', ["I'll never forget the time I broke my arm just before our class trip to Madrid.", "Inês, who had been looking forward to it for months, decided to stay behind with me.", "We spent the weekend watching terrible films and laughing until my arm hurt."],
         topic('development/ministory', 'development', "I'll never forget the time", "I'll never forget the time when")),
        ('Development 2', ["As far as I'm concerned, honesty is of great importance in a friendship.", "Inês never tells me what I want to hear; she tells me what I need to hear, and always kindly.", "Apart from that, another thing that really stands out is how she remembers the small things, like my exam dates."],
         topic('development/opinion', 'development', "As far as I'm concerned", "As far as I'm concerned, … is of great importance.")),
        ('Closing', ["All in all, a true friend is not the one who is there for the fun, but the one who stays for the hard parts.", "If you have a friend like that, make sure you tell them — you won't regret it!"],
         topic('closing/recommend', 'closing', 'make sure you', "If you haven't tried / seen / experienced …, make sure you do — you won't regret it!", 0.5)),
    ]))

A.append(dict(
    id='school-day', title='My perfect school day', wtopic='School', category='descriptive', type='Hypothetical / Descriptive',
    question='If you could plan your perfect school day, what would it be like? What would you learn, and how? Tell us your ideas.',
    guided=[
        ('Opening', ["Why do so many students dread Monday mornings?", "For most of us, the school day feels long, tiring and much the same every week.", "But imagine if we could design it ourselves."]),
        ('Development 1', ["My ideal school day would start at ten, not at eight.", "Teenagers need more sleep than adults, and a tired brain learns very little before nine o'clock."]),
        ('Development 2', ["What makes it so special is that the mornings would be for real projects.", "For example, instead of copying notes about plants, we would grow vegetables in the school garden and measure how fast they grow."]),
        ('Development 3', ["Apart from projects, another thing that really stands out is free choice in the afternoon.", "Students could choose music, coding, sport or languages, so everyone would spend time on something they love."]),
        ('Closing', ["In short, a perfect school day is not about less work.", "Whether you agree or not, there's no denying that students who enjoy learning learn much more."]),
    ],
    default=[
        ('Opening', ["Who has never stared at the classroom clock, counting the minutes until the bell?", "School could be so much more exciting, and if I could plan the perfect day, it would look very different."],
         topic('opening/question', 'opening', 'Who has never', 'Who has never thought of / pictured / imagined', 0.4)),
        ('Development 1', ["My ideal school day would begin at ten o'clock, with breakfast together in the canteen.", "After that, the whole morning would be spent on a real project, such as building a weather station or making a short film.", "In my experience, we remember what we do far better than what we copy from the board."],
         topic('development/describe', 'development', 'My ideal', 'My ideal … features / would feature …')),
        ('Development 2', ["For me personally, the best thing about my plan would be the afternoons.", "Every student would choose two workshops, from robotics to drama, and teachers would teach what they are most passionate about.", "As a result, nobody would be bored."],
         topic('development/opinion', 'development', 'For me personally, the best thing about', 'For me personally, the best thing about … is …', 1.0)),
        ('Closing', ["All in all, a perfect school day is not a day with less learning, but a day with more curiosity.", "And maybe it's time our schools gave it a try."],
         topic('closing/reflect', 'closing', 'All in all', "It's hard to imagine life without …", 0.4)),
    ]))

A.append(dict(
    id='music', title='Music in my life', wtopic='Music', category='opinion', type='Personal / Opinion',
    question='How important is music in your life? When do you listen to it, and could you live without it? Write us an article.',
    guided=[
        ('Opening', ["Who has never felt better after listening to a favourite song?", "For me, music is not just background noise.", "It is part of almost every moment of my day."]),
        ('Development 1', ["One of the key things I love about music is how it changes my mood.", "If I feel stressed before an exam, for instance, a calm playlist helps me breathe and focus."]),
        ('Development 2', ["I'll never forget the time when I went to my first concert with my older brother.", "Thousands of people were singing the same words, and I felt part of something huge."]),
        ('Development 3', ["As far as I'm concerned, music is of great importance when you are learning a language too.", "I have learned more English from song lyrics than from many grammar exercises, because I sing them again and again."]),
        ('Closing', ["In short, I could not live without music.", "Whether you love pop, rock or classical, there's no denying that music leaves a lasting impression on all of us."]),
    ],
    default=[
        ('Opening', ["What is it about a song that can make us laugh, cry or dance within three minutes?", "Music is everywhere: on the bus, in shops, in our headphones.", "For many teenagers, including me, it is impossible to imagine a day without it."],
         topic('opening/question', 'opening', 'What is it about', 'What is it about … that draws people to …')),
        ('Development 1', ["For me personally, music is a kind of medicine.", "When I am nervous before a test, a slow song calms me down; when I need energy for a run, something loud gets me moving.", "I'll never forget my first concert, when thousands of strangers sang every word together."],
         topic('development/opinion', 'development', 'For me personally', 'For me personally, the best thing about … is …', 0.5)),
        ('Development 2', ["Apart from feelings, another thing that really stands out is how music helps me learn.", "Most of my English idioms come from lyrics I have sung hundreds of times.", "As a result, I often know a phrase before my teacher explains it."],
         topic('development/compare', 'development', 'Apart from', 'Apart from …, another thing that really stands out is …', 1.0)),
        ('Closing', ["It's hard to imagine life without music, and I would never want to try.", "Whether you love rap or Mozart, there's no denying that a good song leaves a lasting impression."],
         topic('closing/reflect', 'closing', "It's hard to imagine life without", "It's hard to imagine life without …", 1.0)),
    ]))
