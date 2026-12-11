"""The reviews' Good (Band 4) and Excellent (Band 5) answers, written by hand (11 Dec 2026).

One paragraph for each of the Pass answer's four blocks. [f:] a background, hinge, aim, key, summary, stance or
verdict phrase, [d:] a signpost, [o:] a view, all from skills/writing/reviews/data/reviews-cards-models.json
([Name] stands for the thing reviewed); [c:] a support move, not checked. TYPE names the cards' type whose aims,
keys and verdicts a review may use (None: the shared pools only). tools/build-arr-bands.py checks them.
"""
TYPE = {'ocean-documentary': 'film', 'ed-sheeran-concert': None, 'italian-restaurant-meal': 'restaurant',
        'restaurant-anniversary': 'restaurant', 'surf-camp-portugal': None, 'lonely-planet-spain': 'book',
        'atomic-habits-book': 'book', 'duolingo-app': 'service', 'film-intern': 'film', 'stardew-valley-game': 'product'}
B = {}

B['ocean-documentary'] = {
 'good': [
  "[f:Are you on the lookout for a] documentary that is both beautiful and educational? [f:If so, Our Oceans could be exactly what you need.] This BBC series follows sea life from coral reefs to the darkest depths of the ocean.",
  "[d:What impressed me most was] [f:its utterly captivating cinematography]. Cameras follow creatures that have rarely been filmed before, such as glowing fish two kilometres below the surface. [o:From my point of view,] the narration is just as good, because it makes difficult science easy to follow.",
  "[d:Another aspect worth mentioning is] what it teaches about plastic. I learnt that millions of tonnes of it reach the sea every year, and that tiny pieces are now found inside fish we eat. [o:I have to admit that] this made me stop buying bottled water.",
  "[f:All things considered,] [f:it is an absolute must for] anyone with an interest in nature, and even viewers who normally avoid documentaries will be hooked. [f:I can assure you that] you will never look at the sea in the same way again."],
 'excellent': [
  "[f:Having heard so much about Our Oceans, I was curious to see whether it lived up to its reputation.] [f:From the opening scene, it is clear this is something special.] Over six episodes, the series takes viewers from sunlit coral reefs to ocean trenches deeper than Everest is tall.",
  "[d:What strikes you immediately is] [f:its utterly captivating cinematography]. Filmed with cameras built for the deep sea, it shows creatures that even scientists have rarely seen, including a squid that flashes like a city at night. [o:What blew me away was that] the narration never talks down to viewers, yet it never loses them either.",
  "[d:What really made it memorable was] the episode on plastic pollution. I learnt that roughly a lorry-load of plastic is thought to enter the ocean every minute, and the scene of a turtle tangled in a fishing net was hard to watch. Rather than leaving viewers hopeless, however, it ends with practical steps anyone can take.",
  "[f:I guarantee that] [f:it will not disappoint anyone who is] curious about the natural world, whatever their age. Watch it with your family: the conversations afterwards are half the pleasure."],
}

B['ed-sheeran-concert'] = {
 'good': [
  "[f:Whether you are a fan of] pop [f:or simply looking for something new, Ed Sheeran at Wembley Stadium deserves your attention.] I saw him there last summer with my older sister, and it was the best night of my year.",
  "[d:The first thing that impressed me was] the music itself. He performs completely alone, building each song live with his guitar and a loop pedal. [o:It seems to me that] this makes every song feel new, even the ones you have heard a hundred times.",
  "[d:Another feature worth mentioning is] the stadium. Wembley is enormous, but the huge screens meant that even from the top row we could see every expression on his face. [d:What made it special was] the atmosphere when ninety thousand people sang Perfect together, holding up their phone lights.",
  "[f:All things considered,] [f:it leaves a lasting impression on] everyone there, fan or not. [f:I can assure you that] you will be humming his songs for days afterwards."],
 'excellent': [
  "[f:Having heard so much about Ed Sheeran's Wembley concert, I was curious to see whether it lived up to its reputation.] Ninety thousand tickets, one man and a guitar: on paper, it sounds almost impossible. In reality, it was one of the most remarkable evenings of my life.",
  "[d:What strikes you immediately is] how much he does on his own. Using a loop pedal, he records a rhythm, then a harmony, then a melody, until a single guitar sounds like a full band. [o:I was particularly struck by how] relaxed he seemed, chatting to the crowd as if we were in his living room.",
  "[d:One of the most memorable aspects was] the encore, when the whole stadium lit up with phone torches for Photograph. Wembley is vast, yet the sound was clear in every corner, and the giant screens made even the back rows feel close to the stage. [o:I have to admit that] I had tears in my eyes.",
  "[f:I guarantee that] [f:it will not disappoint anyone who is] even slightly interested in live music. Book early, though: tickets disappear in minutes."],
}

B['italian-restaurant-meal'] = {
 'good': [
  "[f:When it comes to] Italian food, [f:few options can compete with Bella Napoli.] It is a small family restaurant near the old town, and I went there last weekend to celebrate my birthday.",
  "[d:What impressed me most was] [f:a welcoming, relaxed atmosphere] that made us feel at home. The walls are covered in old family photos, and the owner came to every table to recommend his favourite dishes.",
  "[d:By far the best feature is] [f:a signature dish that is simply outstanding]: seafood linguine full of fresh prawns and mussels. [o:In my view,] it tasted even better than the pasta I ate on holiday in Italy. [d:Another aspect worth mentioning is] the price, which is surprisingly low for food of this quality.",
  "[f:All things considered,] [f:it is an absolute must for] [f:a diner who values quality, warmth and good value.] Book a table at the weekend, because it fills up quickly."],
 'excellent': [
  "[f:Having heard so much about Bella Napoli, I was curious to see whether it lived up to its reputation.] [f:From the moment you walk in, it is clear this is somewhere special.] Hidden down a narrow street near the old town, it is the kind of place you could walk past without noticing, which would be a real mistake.",
  "[d:One thing I particularly appreciated was] the feeling of being a guest rather than a customer. The owner, Marco, told us that most recipes came from his grandmother in Naples, and he insisted we try the bread straight from the oven before we had even ordered.",
  "[d:What truly steals the show is] [f:the unmistakable quality of the ingredients]. My seafood linguine came with prawns so fresh they tasted of the sea, and the tiramisu was light enough that I finished it despite being completely full. [o:What I personally loved was that] nothing on the menu felt rushed or mass-produced.",
  "[f:I guarantee that] [f:it will not disappoint anyone who is] [f:looking for somewhere special yet relaxed.] Just make sure you leave room for dessert."],
}

B['restaurant-anniversary'] = {
 'good': [
  "[f:Selecting the right] restaurant for a celebration [f:is never easy, but The Garden Restaurant definitely deserves your attention.] Set in an old Victorian house with a lovely garden, it is where my family celebrated my parents' anniversary last month.",
  "[d:The first thing that impressed me was] the setting. Soft lighting and plenty of space between tables make it easy to talk, and in summer you can eat outside among the roses. [o:It seems to me that] it would suit both a romantic dinner and a family party.",
  "[d:What made it special was] [f:food that is fresh, flavourful and beautifully presented]. I had grilled sea bass with seasonal vegetables, and my father chose a steak he still talks about. [d:Another aspect worth mentioning is] the staff, who surprised my parents with a dessert and a candle.",
  "[f:All things considered,] [f:it is an absolute must for] birthdays, anniversaries or any evening you want to remember. It is not cheap, but [f:I can assure you that] it is worth every cent."],
 'excellent': [
  "[f:If you are looking for a] restaurant to make a celebration unforgettable, [f:then The Garden Restaurant could be the perfect option for you.] Housed in a Victorian villa on the edge of town, it is where we took my parents for their twentieth anniversary, and they have not stopped talking about it since.",
  "[d:What strikes you immediately is] how carefully every detail has been planned. Candles flicker on each table, the chairs are comfortable enough for a long evening, and in summer you can dine on a terrace surrounded by roses. [o:What I personally loved was that] it felt elegant without being stiff.",
  "[d:The real showstopper is] [f:a menu with something to delight everyone], built around what is in season. My sea bass arrived with a lemon butter sauce I would happily have eaten on its own, and even my fussy younger brother cleaned his plate.",
  "[f:All things considered,] [f:it is an absolute must for] anniversaries, graduations and birthdays that deserve more than a pizza. Prices are on the high side, but for a night you want to remember, [f:I guarantee that] it is money well spent."],
}

B['surf-camp-portugal'] = {
 'good': [
  "[f:When it comes to choosing a] sports holiday, [f:the number of options can be overwhelming. Nevertheless, Surf Camp Portugal stands out as a great choice.] It is based on the Algarve coast, where I spent a week learning to surf last July.",
  "[d:What strikes you immediately is] the location. The camp is a short walk from a long sandy beach, and the waves there are small and regular, which is perfect for beginners. [o:In my view,] you could not ask for a better place to start.",
  "[d:One thing that really helped was] the way the holiday was organised. Every day had two lessons, a long lunch break and free time in the evening, so we never felt too tired. [d:Another aspect worth mentioning is] the instructors, who were patient and always had time for questions.",
  "[f:I can assure you that] [f:it will not disappoint anyone who is] keen to try a new sport. By the end of the week, I was standing on the board and already planning my next trip."],
 'excellent': [
  "[f:Whether you are a fan of] water sports [f:or simply looking for something new, Surf Camp Portugal deserves your attention.] Set on the wild Atlantic coast of the Algarve, it offers week-long courses for complete beginners, and I spent one there last summer.",
  "[d:The thing most likely to impress you is] the beach itself: three kilometres of golden sand with gentle, regular waves, framed by orange cliffs. [o:What really impressed me was that] the instructors chose a different spot each morning depending on the wind, so the conditions always suited our level.",
  "[d:What really enhanced the experience was] how smoothly everything ran. Boards and wetsuits were ready when we arrived, lessons were in groups of six, and a minibus took us to the beach and back. [c:As a result,] even the most nervous people in my group were riding waves by Wednesday.",
  "[f:I guarantee that] [f:it will not disappoint anyone who is] willing to fall off a board a hundred times before getting it right. Pack plenty of sun cream, and be warned: you may never want a normal beach holiday again."],
}

B['lonely-planet-spain'] = {
 'good': [
  "[f:If you are looking for a] guide to Spain, [f:then Lonely Planet Spain could be the perfect option for you.] I took it with me on a two-week trip around the country last spring, and I used it every single day.",
  "[d:The first thing that stands out is] how much it covers. There are chapters on every region, with maps, transport tips, places to stay and things to do for every budget. [o:From my point of view,] the restaurant suggestions alone are worth the price.",
  "[d:What I found most valuable was] its honest advice. Unlike many guidebooks, it tells you when an attraction is overpriced or overcrowded and suggests something better nearby. [c:For example,] it sent us to a quiet beach near Cádiz that we would never have found on our own. That is why I prefer it to similar guides.",
  "[f:All things considered,] [f:it is an absolute must for] anyone planning a trip to Spain. [f:I can assure you that] it will save you time and money."],
 'excellent': [
  "[f:Regarded as one of the best] travel guides on the market, [f:few] others [f:can compete with it.] I carried it through eleven Spanish cities last spring, and by the end its pages were covered in notes and coffee stains.",
  "[d:What I found particularly interesting was] the way it goes beyond the usual sights. Alongside the Alhambra and the Sagrada Família, it points you towards village festivals, local markets and walks that most tourists never hear about. [o:It seems to me that] this is what turns a holiday into a real experience.",
  "[d:Above all, what sets it apart is] its honesty. Where other guides praise everything, this one admits when a famous attraction is overcrowded and suggests a quieter alternative. Its short sections on local customs, such as eating dinner after nine, also saved me from some embarrassing moments.",
  "[f:I guarantee that] [f:it will not disappoint anyone who is] planning to explore Spain properly rather than just ticking off the famous sights. Buy the latest edition, though, as prices and opening times change quickly."],
}

B['atomic-habits-book'] = {
 'good': [
  "[f:If you are looking for a] book that can change your study habits, [f:then Atomic Habits could be the perfect option for you.] Written by James Clear, it explains how small daily actions can lead to big results over time.",
  "[d:What impressed me most was] how practical it is. Every chapter ends with simple steps you can try straight away. [o:I have to admit that] I expected another boring self-help book, but I finished it in three days.",
  "[d:What I found most valuable was] the idea of making good habits easy and bad habits difficult. [c:For example,] I now leave my phone in another room while I study, and I get my homework done in half the time.",
  "[f:For any keen reader,] [f:this is a book you cannot afford to miss if you are] trying to become more organised. [f:I can assure you that] its lessons work outside school too."],
 'excellent': [
  "[f:Having heard so much about Atomic Habits, I was curious to see whether it lived up to its reputation.] [f:It stands out as a genuinely rewarding read.] In it, James Clear argues that tiny changes, repeated every day, matter far more than big promises we never keep.",
  "[d:The real strength of Atomic Habits lies in its] clear, practical advice, all of it built on real research. Each chapter takes one idea, explains why it works and then shows how to use it, often with examples from sport, music or everyday life. [o:What I personally loved was that] nothing in it felt out of reach for a teenager.",
  "[d:One thing that really helped was] the idea of habit stacking: attaching a new habit to one you already have. Since reading it, I review ten words of vocabulary every morning while my toast is cooking, and after four months that adds up to over a thousand words.",
  "[f:All things considered,] [f:it is an absolute must for] [f:anyone who values writing that makes you think.] Read one chapter a week, try what it suggests, and see what changes."],
}

B['duolingo-app'] = {
 'good': [
  "[f:When it comes to] learning languages, [f:few options can compete with Duolingo.] This free app teaches dozens of languages through short, game-like lessons, and I have used it every day for three months to learn Spanish.",
  "[d:What impressed me most was] how much fun it makes practice. You earn points, keep a daily streak and climb a weekly league against other learners. [o:It seems to me that] this is why people keep coming back.",
  "[d:Another feature worth mentioning is] [f:a clean, intuitive interface]: even my grandmother learned to use it in five minutes. [c:Because] each lesson takes only a few minutes, I can fit one in on the bus or before bed.",
  "[f:All things considered,] [f:it is an absolute must for] anyone starting a new language. It will not make you fluent on its own, but [f:I can assure you that] it will keep you practising."],
 'excellent': [
  "[f:Are you on the lookout for a] way to learn a language without spending a cent? [f:If so, Duolingo could be exactly what you need.] [f:It has quickly become part of my daily routine]: I have opened it every single day for the last hundred and four days.",
  "[d:What strikes you immediately is] how cleverly it turns study into a game. Streaks, points and weekly leagues tap into the same competitive spirit that keeps people playing video games, only this time the reward is real progress. [o:I have to admit that] I have practised Spanish at midnight just to protect my streak.",
  "[d:What I found most valuable was] [f:genuinely impressive personalisation]: the app notices which words you keep getting wrong and quietly brings them back until they stick. [c:That said,] it is better at vocabulary than conversation, so I combine it with speaking practice at school.",
  "[f:I guarantee that] [f:it will not disappoint anyone who is] [f:looking for genuine everyday usefulness.] Five minutes a day may not sound like much, but it adds up faster than you would think."],
}

B['film-intern'] = {
 'good': [
  "[f:If you are looking for a] film that is funny but also warm, [f:then The Intern could be the perfect option for you.] It tells the story of Ben, a seventy-year-old widower who becomes an intern at a young fashion company.",
  "[d:What impressed me most was] [f:a central performance that is nothing short of remarkable] from Robert De Niro. I expected Ben to be confused by technology and modern offices, but instead he quietly becomes the person everyone turns to for help.",
  "[d:What made it special was] the way Ben changes his young boss, Jules, played by Anne Hathaway. [o:In my view,] the most surprising moment is when he gives her advice about her business and her family, and she actually listens. It made me think about how much older people can teach us.",
  "[f:For anyone who loves cinema,] [f:this is a film you cannot afford to miss if you are] tired of loud action films. [f:I can assure you that] it will leave you smiling."],
 'excellent': [
  "[f:By far one of the best] feel-good films of recent years [f:is The Intern.] Written and directed by Nancy Meyers, it follows Ben, a retired widower who, at seventy, signs up for an internship at a fast-growing online fashion company.",
  "[d:What strikes you immediately is] [f:a central performance that is nothing short of remarkable] from Robert De Niro, an actor best known for playing tough gangsters. Here he is gentle, patient and funny, and [o:I was particularly struck by how] much he says with a single look.",
  "[d:What really made it memorable was] how Ben breaks every stereotype about older people. Instead of struggling to keep up, he becomes the calmest person in a chaotic office, fixing problems simply by noticing what others are too busy to see. Even more surprisingly, it is Ben who gives his young boss the confidence to keep running her own company.",
  "[f:I guarantee that] [f:it will not disappoint anyone who is] [f:looking for original, intelligent storytelling.] Watch it with your grandparents: you may find you have more in common than you think."],
}

B['stardew-valley-game'] = {
 'good': [
  "[f:Are you on the lookout for a] relaxing video game? [f:If so, Stardew Valley could be exactly what you need.] In it, you inherit your grandfather's old farm and try to bring it back to life.",
  "[d:The first thing that impressed me was] the gameplay. You can grow crops, look after animals, go fishing, explore mines and make friends with the people in the village. [o:In my view,] the best part is that you decide what to do each day.",
  "[d:Another feature worth mentioning is] the graphics. They are simple pixel art, but full of colour and small details, like leaves changing with the seasons. [d:What made it special was] the feeling of progress: every day, your farm grows a little, so you always want to play one more day.",
  "[f:All things considered,] [f:it is an absolute must for] gamers who want something calm. [f:I can assure you that] you will lose track of time."],
 'excellent': [
  "[f:When it comes to choosing a] video game, [f:the number of options can be overwhelming. Nevertheless, Stardew Valley stands out as a great choice.] Built by one developer over four years, it puts you in charge of a run-down farm in a small country town.",
  "[d:What strikes you immediately is] the freedom. One day you might plant parsnips and fish by the river; the next, you might explore a mine full of monsters or bring a gift to a neighbour whose birthday it is. [o:It seems to me that] no two players ever build quite the same life.",
  "[d:What really adds to the experience is] its charming pixel art, where cherry trees blossom in spring and snow settles on the rooftops in winter. Yet the real hook is the gentle sense of progress: each day ends with a little more achieved, so 'just one more day' easily becomes a whole evening.",
  "[f:I guarantee that] [f:it will not disappoint anyone who is] after a game that calms you down rather than winding you up. Be warned, though: your homework may suffer."],
}
