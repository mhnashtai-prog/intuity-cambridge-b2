# Six more stories (12 Dec 2026), so the bank holds ten. The owner: "10 stories would be enough; it is not a popular
# choice amongst candidates". Each is a B2 First for Schools story task in our own words: a first sentence the story
# must begin with, two things it must include, and two answers: Answer A (guided, the plain story words of the
# model cards) and Answer B (`paragraphs`, the Option the gallery shows after it). Good and Excellent are in
# tools/story-bands.py. tools/add-stories.py writes these into narrative-questions.json and narrative-samples.json.
# «» marks a key expression, as in the four stories before them.

S = []

S.append(dict(
    key='lucy', title='The Ticket', topic='The Ticket',
    opening='Lucy checked her pocket for the third time, but the concert ticket was gone.',
    prompt='Your story must begin with this sentence. Write for your school English magazine.',
    must=['a bus driver', 'a song'], rx=(r'driver', r'\bsong\b'),
    points=['Continue from the given line: why does the ticket matter so much?', 'Bring in the bus driver and build what happens', 'Bring in the song and resolve the story'],
    guided=[
        ("Lucy checked her pocket for the third time, but the concert ticket was gone. It was «late that evening» and the street outside the stadium was «busy». She had saved for months to see her favourite band, and the concert started in twenty minutes.",
         "SCENE (Set the Scene): the given line first, then a plain time ('late that evening') and a plain atmosphere word ('busy')."),
        ("She «went» back to the bus stop and «looked» everywhere. «Then» she remembered: she had taken her phone out on the bus, and the ticket had probably fallen out. 'What am I going to do?' she «asked» her friend Kate.",
         "DEVELOP (Develop the Action): plain verbs ('went', 'looked'), a simple linker ('Then') and a plain speech verb ('asked') move the search on."),
        ("«Suddenly» a bus stopped next to them and the driver «jumped» out. He was holding a small piece of paper. 'Is this yours?' he «shouted». It was her ticket! He had found it on the floor. For a second, «she could not move».",
         "TENSION (Build the Tension): 'Suddenly' brings in the bus driver the task needs, and plain verbs ('jumped', 'shouted') and a plain reaction ('she could not move') show the moment."),
        ("«In the end», Lucy got to the concert just in time. When the band played her favourite song, she sang every word. She was very «happy» that night, and «she will never forget it».",
         "RESOLUTION (Resolve & Reflect): a plain closing marker ('In the end'), the song the task asks for, a plain feeling word ('happy') and a simple reflection ('she will never forget it')."),
    ],
    paragraphs=[
        ("Lucy checked her pocket for the third time, but the concert ticket was gone. Outside the stadium, the air was «electric» and thousands of fans were pushing towards the gates. She had saved for months for this night, and «her hands would not keep still».",
         "SCENE (Step 1 — how it started): begins with the exact given line, then sets the mood with 'electric' and shows her panic with 'her hands would not keep still'."),
        ("«As soon as» she had searched every pocket twice, she «hurried» back along the road. «While» she was retracing her steps, she remembered the bus: she had pulled out her phone to take a selfie. «By the time» she reached the stop, the bus had gone.",
         "DEVELOP (Step 2 — what happened): time connectives move the search on — 'As soon as', 'While', 'By the time' — and the bus brings in the driver the task needs."),
        ("«Just then», a horn sounded behind her. A bus had stopped, and the driver was waving something out of the window. 'Lost something?' he «called out», grinning. In his hand was her ticket. «To her amazement», he had driven back on his break to find her.",
         "TENSION → THE DRIVER (Step 3 — details): the interrupter 'Just then' turns the story, and 'To her amazement' delivers the required bus driver."),
        ("«Luckily», Lucy reached her seat just as the lights went down. When the band played the song she loved most, she sang it at the top of her voice. «Looking back», it was not the music she remembered best, but the kindness of a stranger.",
         "RESOLUTION (Step 4 — how it ended): 'Luckily' resolves the tension, the song the task asks for arrives, and 'Looking back' gives the reflective final touch."),
    ]))

S.append(dict(
    key='ben', title='The Match', topic='The Match',
    opening='Ben had never been so nervous before a football match.',
    prompt='Your story must begin with this sentence. Write for an English-language magazine for teenagers.',
    must=['a phone call', 'an injury'], rx=(r'\bcall|phoned|rang\b', r'injur|ankle'),
    points=['Continue from the given line: why does this match matter so much?', 'Bring in the injury and build what happens', 'Bring in the phone call and resolve the story'],
    guided=[
        ("Ben had never been so nervous before a football match. It was «one rainy afternoon» and the pitch was «cold» and wet. It was the final of the school cup, and a scout from a big club was watching.",
         "SCENE (Set the Scene): the given line first, then a plain time ('one rainy afternoon') and a plain atmosphere word ('cold')."),
        ("Ben «walked» onto the pitch and «looked» at the crowd. «Then» the game started. «After that», his team scored, and everyone cheered. But ten minutes later, his friend Rui fell and «said» that his ankle hurt badly. He had to leave the game.",
         "DEVELOP (Develop the Action): plain verbs ('walked', 'looked'), simple linkers ('Then', 'After that') and a plain speech verb ('said'). The injury the task needs arrives here."),
        ("At half-time, «suddenly» Ben's phone rang. It was Rui, calling from the bench. 'You can do it,' he said. Ben felt much better. In the last minute he «ran» past two players and scored. «His heart was beating fast».",
         "TENSION (Build the Tension): 'suddenly' brings the phone call the task asks for, and a plain verb ('ran') and a plain reaction ('his heart was beating fast') show the moment."),
        ("«In the end», Ben's team won the cup. Rui watched from the bench with ice on his ankle and cheered for him. Ben was very «happy», and «he learned a lot that day».",
         "RESOLUTION (Resolve & Reflect): a plain closing marker ('In the end'), a plain feeling word ('happy') and a simple reflection ('he learned a lot that day')."),
    ],
    paragraphs=[
        ("Ben had never been so nervous before a football match. The sky was «heavy» with rain, and the pitch was «bitterly cold». It was the final of the school cup, and somewhere in the small crowd sat a scout from the city's biggest club.",
         "SCENE (Step 1 — how it started): begins with the exact given line, then sets the mood with atmosphere adjectives — 'heavy', 'bitterly cold' — and the scout raises the stakes."),
        ("«After a while», Ben began to relax. His team took the lead, and «while» the crowd was still cheering, his best friend Rui went down with a cry. He was holding his ankle, and the coach «insisted» that he should not play on.",
         "DEVELOP (Step 2 — what happened): time connectives move the action on — 'After a while', 'while' — and the required injury arrives, with the speech verb 'insisted'."),
        ("At half-time Ben sat alone, shaking. «All of a sudden», his phone buzzed: it was Rui, calling from the bench. 'Play for both of us,' he said. In the last minute, Ben «darted» past two defenders and scored.",
         "TENSION → THE CALL (Step 3 — details): the interrupter 'All of a sudden' brings the required phone call, and the vivid verb 'darted' carries the winning goal."),
        ("«Fortunately», Rui's injury was not serious. «To Ben's delight», the scout invited him for a trial the following week. «Looking back», he knew the goal belonged to Rui as much as to him.",
         "RESOLUTION (Step 4 — how it ended): 'Fortunately' and 'To Ben's delight' resolve the story, and 'Looking back' gives the reflective final touch."),
    ]))

S.append(dict(
    key='sara', title='The Old House', topic='The Old House',
    opening='As soon as Sara opened the door of the old house, she knew something was wrong.',
    prompt='Your story must begin with this sentence. Write for an English-language website for young people.',
    must=['a strange noise', 'a letter'], rx=(r'noise', r'letter|envelope'),
    points=['Continue from the given line: why is Sara alone in the house?', 'Bring in the strange noise and build the tension', 'Bring in the letter and resolve the story'],
    guided=[
        ("As soon as Sara opened the door of the old house, she knew something was wrong. It was «late that evening» and the hall was «dark» and «cold». Her family had moved in that morning, and her parents were still at the shops.",
         "SCENE (Set the Scene): the given line first, then a plain time ('late that evening') and plain atmosphere words ('dark', 'cold')."),
        ("Sara «walked» into the kitchen and «looked» around. «Then» she heard a strange noise upstairs. It sounded like someone moving furniture. She called her mum. 'It's an old house,' her mum «said». 'Don't worry.'",
         "DEVELOP (Develop the Action): plain verbs ('walked', 'looked'), a simple linker ('Then') and a plain speech verb ('said'). The strange noise the task needs arrives here."),
        ("Sara went upstairs slowly. The noise was coming from a small cupboard. «Suddenly» the door opened and a black cat «jumped» out. «Her heart was beating fast». Behind the cat, on the floor, there was an old letter.",
         "TENSION (Build the Tension): 'Suddenly' turns the story, a plain verb ('jumped') and a plain reaction ('her heart was beating fast') show the moment, and the letter appears."),
        ("The letter was from a girl who had lived in the house fifty years before. She asked the new family to love the house as she had. «In the end», Sara kept the cat. She was «happy» that night, and «she will never forget it».",
         "RESOLUTION (Resolve & Reflect): a plain closing marker ('In the end'), a plain feeling word ('happy') and a simple reflection ('she will never forget it')."),
    ],
    paragraphs=[
        ("As soon as Sara opened the door of the old house, she knew something was wrong. The hall was «strangely quiet», and «shadows stretched across the floor». Her family had moved in that day, but her parents had gone out for pizza, leaving her alone.",
         "SCENE (Step 1 — how it started): begins with the exact given line, then builds an uneasy mood with 'strangely quiet' and the sensory detail 'shadows stretched across the floor'."),
        ("«After a while», she began to unpack her room. «While» she was hanging up her clothes, a strange noise came from the ceiling: a slow scratching, then a soft thump. She «crept» to the attic stairs and «hesitated».",
         "DEVELOP (Step 2 — what happened): time connectives — 'After a while', 'While' — move the action on, the required strange noise arrives, and the action verbs 'crept' and 'hesitated' slow her down."),
        ("«All at once», the attic door swung open. Something «darted» past her feet and Sara screamed. It was only a thin grey cat. Under the box where it had been sleeping lay an envelope, yellow with age, addressed 'To whoever lives here next'.",
         "TENSION → THE LETTER (Step 3 — details): the interrupter 'All at once' and the vivid verb 'darted' give the shock, then the required letter appears."),
        ("«To her surprise», the letter was from a girl called Joan, written in 1975, asking the new family to love the house as she had. «Fortunately», the cat stayed too. «Looking back», Sara thinks the house chose her that night.",
         "RESOLUTION (Step 4 — how it ended): 'To her surprise' and 'Fortunately' resolve the mystery, and 'Looking back' gives the reflective final touch."),
    ]))

S.append(dict(
    key='dan', title='Lost in the City', topic='Lost in the City',
    opening='The coach had left without them, and Dan and Mia were alone in a city they did not know.',
    prompt='Your story must begin with this sentence. Write for your school English magazine.',
    must=['a map', 'a kind stranger'], rx=(r'\bmap\b', r'stranger|woman|\bman\b'),
    points=['Continue from the given line: how did Dan and Mia get left behind?', 'Bring in the map and build what happens', 'Bring in the kind stranger and resolve the story'],
    guided=[
        ("The coach had left without them, and Dan and Mia were alone in a city they did not know. It was «one summer morning» and the streets of Rome were «busy» and «warm». Their phones had no battery, and the class was on its way to a museum.",
         "SCENE (Set the Scene): the given line first, then a plain time ('one summer morning') and plain atmosphere words ('busy', 'warm')."),
        ("Dan «looked» in his school bag and «took» out a paper map. «Then» they «walked» towards the river, but all the streets looked the same. «After that», they got lost again. 'We will never find them,' Mia «said».",
         "DEVELOP (Develop the Action): plain verbs ('looked', 'took', 'walked'), simple linkers ('Then', 'After that') and a plain speech verb ('said'). The map the task needs arrives here."),
        ("«Suddenly» an old woman stopped and «asked» if they needed help. She looked at the map and smiled. 'The museum is near my flat,' she said. She walked with them for twenty minutes. When they arrived, their teacher «ran» towards them.",
         "TENSION (Build the Tension): 'Suddenly' brings in the kind stranger the task asks for, and a plain verb ('ran') ends the search."),
        ("«In the end», their teacher was not angry, only relieved. Dan and Mia thanked the kind woman many times. They were very «tired» but «happy», and «they learned a lot that day».",
         "RESOLUTION (Resolve & Reflect): a plain closing marker ('In the end'), plain feeling words ('tired', 'happy') and a simple reflection ('they learned a lot that day')."),
    ],
    paragraphs=[
        ("The coach had left without them, and Dan and Mia were alone in a city they did not know. The streets of Rome were «busy» and «golden» in the afternoon heat. Worse still, both their phones were dead, and the class was heading to a museum across the city.",
         "SCENE (Step 1 — how it started): begins with the exact given line, then sets the scene with 'busy' and 'golden', and the dead phones raise the stakes."),
        ("«After a while», Dan remembered the paper map in his bag. They «set off» towards the river, but every street seemed to curve back on itself. «By the time» they reached the same fountain for the third time, Mia was close to tears.",
         "DEVELOP (Step 2 — what happened): time connectives — 'After a while', 'By the time' — move the action on, and the required map arrives."),
        ("«Just then», an elderly man selling flowers «called out» to them in English. He studied the map, laughed and turned it the right way up. «To their amazement», he closed his stall and walked them all the way to the museum.",
         "TENSION → THE STRANGER (Step 3 — details): the interrupter 'Just then' and the speech verb 'called out' bring the required kind stranger, and 'To their amazement' shows the surprise."),
        ("«Luckily», their teacher was waiting at the entrance, more relieved than angry. «Fortunately», the story became the best part of the trip. «Looking back», Dan realised that a stranger's kindness had taught him more than any museum.",
         "RESOLUTION (Step 4 — how it ended): 'Luckily' and 'Fortunately' resolve the story, and 'Looking back' gives the reflective final touch."),
    ]))

S.append(dict(
    key='ana', title='The Audition', topic='The Audition',
    opening='Ana took a deep breath and walked onto the empty stage.',
    prompt='Your story must begin with this sentence. Write for an English-language magazine for teenagers.',
    must=['a guitar', 'a piece of advice'], rx=(r'guitar', r'advice'),
    points=['Continue from the given line: why is Ana on the stage?', 'Bring in the guitar and build what happens', 'Bring in the advice and resolve the story'],
    guided=[
        ("Ana took a deep breath and walked onto the empty stage. It was «one rainy afternoon» and the school hall was «quiet» and «dark». Three teachers sat at a table. They were choosing singers for the end-of-year show.",
         "SCENE (Set the Scene): the given line first, then a plain time ('one rainy afternoon') and plain atmosphere words ('quiet', 'dark')."),
        ("Ana «took» her guitar out of its case. «Then» she started to play, but she forgot the words of her song and stopped. «After that», the music teacher «said», 'Don't look at us. Look at the back wall and sing for yourself.'",
         "DEVELOP (Develop the Action): a plain verb ('took'), simple linkers ('Then', 'After that') and a plain speech verb ('said'). The guitar and the advice the task needs arrive here."),
        ("Ana closed her eyes and started again. «Suddenly» the words came back. «Her heart was beating fast», but her voice was strong. When she finished, the teachers clapped, and one of them «jumped» up.",
         "TENSION (Build the Tension): 'Suddenly' turns the story, and a plain reaction ('her heart was beating fast') and a plain verb ('jumped') show the moment."),
        ("«In the end», Ana got a place in the show. She often remembered the teacher's advice before she sang. She was very «happy», and «it was a good lesson».",
         "RESOLUTION (Resolve & Reflect): a plain closing marker ('In the end'), a plain feeling word ('happy') and a simple reflection ('it was a good lesson')."),
    ],
    paragraphs=[
        ("Ana took a deep breath and walked onto the empty stage. The school hall was «hushed», and a single spotlight threw her shadow across the floor. At a long table, three teachers were waiting to choose the singers for the summer show.",
         "SCENE (Step 1 — how it started): begins with the exact given line, then sets a tense mood with the atmosphere adjective 'hushed' and the single spotlight."),
        ("«As» she tuned her guitar, her fingers «trembled». She played the first chords, but halfway through the first verse her mind went blank. She stopped, and the silence seemed endless. «Then» the music teacher, Mr Costa, leaned forward.",
         "DEVELOP (Step 2 — what happened): the time conjunction 'As' and the verb 'trembled' bring in the required guitar and her nerves; 'Then' sets up the turning point."),
        ("'Forget us,' he «said» gently. 'Sing to the person you wrote this for.' Ana thought of her grandmother, and «all at once» the words came flooding back. She sang the whole song without stopping, and when the last note faded, nobody moved.",
         "TENSION → THE ADVICE (Step 3 — details): the required piece of advice, then the interrupter 'all at once' brings the words back."),
        ("«To her delight», Ana got the solo. «Fortunately», she had not given up. «Looking back», that one piece of advice has helped her before every performance since.",
         "RESOLUTION (Step 4 — how it ended): 'To her delight' and 'Fortunately' resolve the story, and 'Looking back' gives the reflective final touch."),
    ]))

S.append(dict(
    key='leo', title='The Box', topic='The Box',
    opening='Leo knew he should not open the box, but he could not stop himself.',
    prompt='Your story must begin with this sentence. Write for an English-language website for young people.',
    must=['a key', 'a promise'], rx=(r'\bkey\b', r'promise'),
    points=['Continue from the given line: whose box is it?', 'Bring in the key and build what happens', 'Bring in the promise and resolve the story'],
    guided=[
        ("Leo knew he should not open the box, but he could not stop himself. It was «one summer morning» and his grandfather's house was «quiet». His grandfather had gone to the market, and the old wooden box sat on his desk with a small key next to it.",
         "SCENE (Set the Scene): the given line first, then a plain time ('one summer morning') and a plain atmosphere word ('quiet'). The key the task needs is there from the start."),
        ("Leo «took» the key and opened the box. Inside there were old photos and medals. «Then» he found a letter with his name on it. «After that», he heard the front door. His grandfather was back. 'What are you doing?' he «asked».",
         "DEVELOP (Develop the Action): a plain verb ('took'), simple linkers ('Then', 'After that') and a plain speech verb ('asked') move the action on."),
        ("«Leo could not move». His face went red. «Suddenly» his grandfather smiled. 'I wanted to give you that box on your sixteenth birthday,' he said. 'Read the letter.' In the letter, his grandfather told the story of his life.",
         "TENSION (Build the Tension): a plain reaction ('Leo could not move') and 'Suddenly' turn the story from fear to surprise."),
        ("«In the end», Leo made a promise: he would keep the box safe and give it to his own children one day. He was «sad» that he had not waited, but «happy» too. «He will never forget it».",
         "RESOLUTION (Resolve & Reflect): a plain closing marker ('In the end'), the promise the task asks for, plain feeling words ('sad', 'happy') and a simple reflection ('He will never forget it')."),
    ],
    paragraphs=[
        ("Leo knew he should not open the box, but he could not stop himself. His grandfather's study was «still» and warm, and the old wooden box sat on the desk with a small brass key beside it, as if it were waiting for him.",
         "SCENE (Step 1 — how it started): begins with the exact given line, then sets a quiet, tempting scene with 'still' and the required key."),
        ("«The moment» he heard his grandfather's car leave, Leo turned the key. «While» he was lifting out old photographs and a row of medals, he «noticed» an envelope at the bottom. On it, in shaky handwriting, was his own name.",
         "DEVELOP (Step 2 — what happened): time connectives — 'The moment', 'While' — move the action on, and 'noticed' brings in the envelope."),
        ("«Just as» he began to open it, the front door banged. «Before he could move», his grandfather was in the doorway. Leo waited for the shouting, but instead the old man sat down beside him and said quietly, 'I hoped you would find it one day.'",
         "TENSION → THE SURPRISE (Step 3 — details): 'Just as' and the interrupter 'Before he could move' build the tension, then the grandfather's words turn it round."),
        ("«To Leo's relief», they read the letter together: the story of how his grandfather had come to the country with nothing. «Looking back», the promise Leo made that afternoon, to keep the family's story alive, was the most important of his life.",
         "RESOLUTION (Step 4 — how it ended): 'To Leo's relief' resolves the tension, the required promise arrives, and 'Looking back' gives the reflective final touch."),
    ]))
