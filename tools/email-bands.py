"""The emails' Good (Band 4) and Excellent (Band 5) answers, written by hand (11 Dec 2026).

One paragraph a block of the Pass answer, in its order. Marks: [g:greeting] [d:signpost] [o:view]
[f:a phrase from the email model cards: hinge, aim, key line, close, sign-off] [c:a support move, not checked].
tools/build-email-story-bands.py checks every [g:], [d:], [o:] and [f:] against
skills/writing/emails/data/emails-cards-models.json (the register's shared pools and the email's own type).
"""
B = {}

B['formal-email-1'] = {
 'good': [
  "[g:Dear Sir or Madam,] [f:I am writing to apply for] [f:the position of] weekend receptionist [f:advertised on your website.] [d:I am particularly drawn to this opportunity because] I train at a gym myself and enjoy helping people feel welcome.",
  "[f:Over the past few years, I have gained valuable experience in] customer service. [c:Last summer, for example,] I worked on the reception desk of a small hotel, where I answered the telephone and managed bookings. [d:Furthermore,] [o:I would like to stress that] I am reliable and calm under pressure, and I speak English and Portuguese fluently.",
  "Before I complete my application, I would be grateful for some further details. Could you tell me how many hours the weekend shift involves, and whether it changes during the holidays? [d:It is also worth mentioning that] I am free for an interview on any weekday afternoon, so I would like to know when interviews will take place.",
  "[f:Thank you for your time and consideration.] [f:I look forward to hearing from you.] [f:Yours faithfully,] Ana Silva"],
 'excellent': [
  "[g:Dear Sir or Madam,] [f:I am writing with reference to] [f:the part-time] weekend receptionist [f:position advertised on your website.] [d:What excites me most about this role is that] it combines two things I enjoy: meeting people and keeping busy. As a gym member for three years, I know how much a warm welcome matters.",
  "Last summer I worked on the reception desk of a busy hotel in Lisbon, where I handled bookings, questions and the occasional complaint. [f:These experiences have enabled me to] stay polite and calm even when the queue reaches the door. [d:Moreover,] [o:I am confident that] my English and Portuguese would help with any visitors who do not speak the local language.",
  "Before I complete my application, I would be grateful if you could clarify two points. How many hours does the weekend shift involve, and does the timetable change during the school holidays? I would also like to know when interviews are likely to take place, [c:as] I am free on any weekday afternoon.",
  "[f:Thank you for considering my application.] [f:I look forward to the opportunity to speak with you.] [f:Yours faithfully,] Ana Silva"],
}

B['formal-email-2'] = {
 'good': [
  "[g:Dear Sir or Madam,] [f:I recently came across your advertisement and was immediately interested] in your intensive English course. [d:By way of background,] I am planning to spend this summer in the UK, and I would like to book a place before the course fills up.",
  "[f:I would like to know the start date and the weekly schedule], [c:as] I can only travel in July or August. [f:I would also appreciate details of the total cost and any fees], [c:for example] whether course materials and the final examination are included in the price.",
  "[d:In addition,] I am particularly interested in your host families. Could you tell me whether meals are included, and how far the families live from the school? [c:As] I will be travelling with a friend, [f:it would be helpful to confirm whether] we could stay with the same family.",
  "[f:Please also advise on the accepted methods of payment] and on how to register. [f:Thank you in advance for your help.] [f:I look forward to receiving the information.] [f:Yours faithfully,] Daniel Costa"],
 'excellent': [
  "[g:Dear Sir or Madam,] [f:I am writing to ask for] [f:further details regarding the] intensive English course [f:currently on offer.] I hope to sit the B2 First exam next year, and [f:your course appears to cover exactly the areas I need], particularly speaking and writing.",
  "[f:I would like to know the start date and the weekly schedule], since my exams at school finish in late June. I would also like to know whether the fees cover course materials and the final examination, [c:as] I need to plan my budget carefully.",
  "[d:I should also mention that] I would prefer to stay with a host family [c:rather than] in a residence, [c:since] speaking English at home would help me even more. [f:Could you also let me know about] the families' location and whether meals are included? As I am travelling with a friend, it would also help to know if we could share a family.",
  "[f:Please also advise on the accepted methods of payment] and how to register. [f:Thank you in advance for your assistance.] [f:I look forward to hearing from you soon.] [f:Yours faithfully,] Daniel Costa"],
}

B['formal-email-3'] = {
 'good': [
  "[g:Dear Sir or Madam,] [f:I am writing to complain about] my family's stay at your hotel from 3 to 6 July. [f:I have been a loyal customer for some time]; [f:unfortunately, on this occasion my experience was disappointing].",
  "[d:The situation is that] our room was far smaller than the photographs on your website suggested, and it had not been properly cleaned. [d:In addition,] the air conditioning did not work, despite two calls to reception. [d:Most importantly,] the swimming pool, the main reason we chose your hotel, was closed all week.",
  "[c:Because of the heat,] none of us slept well, and my two children were tired and upset every day. What should have been a relaxing break turned into a stressful one. [d:For this reason,] I would appreciate a partial refund, or a substantial discount on a future booking.",
  "[f:I trust this matter will be resolved promptly.] [f:I look forward to your prompt response.] [f:Yours faithfully,] Marta Ferreira"],
 'excellent': [
  "[g:Dear Sir or Madam,] [f:I am writing with reference to] my stay at your hotel from 3 to 6 July. [f:I have been a loyal customer for several years and always satisfied until now], which is why I was so surprised by what we found this time.",
  "[f:I was extremely disappointed to find that] our room was half the size shown in your photographs, with dust under the beds and a stained carpet. [d:Furthermore,] the air conditioning never worked, [c:although] I reported it to reception twice. [d:Most importantly,] the swimming pool, which your website describes as the heart of the hotel, was closed for our whole stay without any warning.",
  "[c:As a result,] my family spent three nights in temperatures above thirty degrees, and my children, who had talked about the pool for weeks, were in tears on the first morning. [d:Given the above,] I would ask for a refund of one night's stay, or a discount of a similar value on a future booking.",
  "[f:I trust this matter will be resolved quickly.] [f:I await your reply.] [f:Yours faithfully,] Marta Ferreira"],
}

B['informal-email-1'] = {
 'good': [
  "[g:Hi Sofia,] [f:What fantastic news about] your university place! [f:That's brilliant.] [f:You've worked so hard for this] over the last two years, and [o:I have to say,] nobody deserves it more than you.",
  "[f:You must be over the moon]! So, when do you start, and have you found somewhere to live yet? [d:Another thing is that] I'm dying to know what made you choose that course in the end, because last time we spoke, you still couldn't decide between the two.",
  "[d:Anyway,] [f:we absolutely have to celebrate properly] before you leave. How about a picnic on the beach with the whole gang on Saturday afternoon? [f:Everyone here is thrilled for you too], so it won't be hard to get them together. If the weather's bad, we can move it to my place.",
  "[f:So happy for you, honestly.] [f:Give me a call when you can!] [f:Love,] Beatriz"],
 'excellent': [
  "[g:Hi Sofia,] [f:I just heard your amazing news] and I actually screamed when I read your message! [f:I always knew you could do it], [c:even when] you were revising at midnight and swearing you'd never get in.",
  "[f:You must be over the moon], so tell me everything. When does term start, and have you found somewhere to live yet? [o:I reckon] you'd love sharing a flat with other students, [c:but] I know you were thinking about living in halls. And what made you choose that course in the end?",
  "[d:Anyway,] [f:I'm already planning how we can mark the occasion]. How about dinner at that little Italian place you love, then ice cream by the river with the others? If you'd rather keep it small, we could watch a film at mine instead. Either way, it's my treat.",
  "[f:Congratulations again — you've earned it!] [f:Let me know when you're free!] [f:Love,] Beatriz"],
}

B['informal-email-2'] = {
 'good': [
  "[g:Hi Tomás,] [f:How do you fancy coming to] my birthday weekend next month? It's on 14th and 15th March, and [f:it wouldn't be the same without you].",
  "[d:Just to fill you in,] [f:it's going to be at] my parents' house by the sea. On Saturday morning we're walking along the coast, and then there'll be a barbecue in the garden. [o:I reckon] you'll love the evening, [c:because] a few people are bringing guitars. [f:You could even stay over at mine], as there's a spare room.",
  "[f:Don't worry about a thing — I've got it covered]: I'll pick you up from the station on Friday evening. If the whole weekend is too much, you could always come just for the Saturday. [f:Just let me know if you can make it] by the end of the month, so I can count numbers.",
  "[f:Fingers crossed you can make it.] [f:Text me when you know!] [f:Cheers,] Rui"],
 'excellent': [
  "[g:Hi Tomás,] [f:I'm writing because I'd love you to come to] my birthday weekend on 14th and 15th March. [f:Loads of the old gang will be there], and [f:it wouldn't be the same without you].",
  "[d:So here's what's happening:] on Saturday we're walking the cliff path to the lighthouse, [c:which] takes about two hours, and then there'll be a barbecue at my parents' place. Mum is making her famous grilled sardines, [c:so] come hungry! In the evening a few people are bringing guitars, so it'll probably turn into a singalong around the fire.",
  "[f:You could even stay over at mine], as the spare room is all yours, and I'll pick you up from the station on Friday evening. [c:If] the whole weekend is too much, just come for the Saturday: [f:it's going to be a really relaxed, fun day] either way.",
  "[f:Really hope you can come!] [f:Let me know soon!] [f:Take care,] Rui"],
}

B['informal-email-3'] = {
 'good': [
  "[g:Hi Carla,] [f:I'm so sorry about] [f:missing your] exhibition on Friday. [f:I hate the thought of having let you down], [c:especially] after all the hours of work you put into it.",
  "[f:There's no excuse, but let me explain.] [d:Basically,] my train was cancelled at the last minute, and the next one wasn't for two hours. I tried to call you to warn you, but my phone had died. [o:To be honest,] I should have left much earlier, so that part is completely my fault.",
  "[f:I'd love to put things right.] How about I take you out for pizza at that place by the river next weekend, just the two of us? [d:Also,] if the exhibition is still on, you could show me round it properly, because I really want to see your work.",
  "[f:I hope you can forgive me.] [f:Let me know we're okay?] [f:Love,] Inês"],
 'excellent': [
  "[g:Hi Carla,] [f:I owe you a huge apology for] missing your exhibition on Friday. I know how many evenings you spent getting it ready, and [f:I've felt awful about it ever since].",
  "[f:There's no excuse, but let me explain.] My train was cancelled at the last minute, and by the time the next one arrived, the gallery was closing. I tried to call you, but my phone had died. [o:To be honest,] [f:I should have handled it much better]: if I'd set off an hour earlier, I'd have been there.",
  "[f:Let me make it up to you somehow.] How about dinner at the Thai place next weekend, my treat? [d:On top of that,] if the exhibition is still open, I'd love you to show me round it and tell me the story behind each piece. [f:I promise it won't happen again].",
  "[f:I really am sorry.] [f:Speak soon, I hope.] [f:Love,] Inês"],
}

B['informal-email-4'] = {
 'good': [
  "[g:Hi Miguel,] [f:I got your message about] studying abroad, and [o:I have to say,] it's completely normal to feel nervous. I was exactly the same before I left, and it turned out to be the best year of my life.",
  "[f:If I were you, I'd start by] saying yes to everything in the first few weeks, even when you're tired. [f:A friend of mine did exactly that and] ended up with friends from all over the world. [d:Another thing is that] clubs are a great way in, [c:so] join one in your first month.",
  "[c:Before you leave,] [f:have you thought about] learning a few useful phrases and finding out how the local buses work? You could also set up a weekly video call with your family. [f:Don't be too hard on yourself] if the first days feel strange.",
  "[f:Hope that helps a bit.] [f:Message me anytime.] [f:All the best,] Pedro"],
 'excellent': [
  "[g:Hi Miguel,] [f:I've been thinking about what you said about] going abroad, and honestly, being nervous just shows how much it matters to you. [o:To be honest,] I spent my first night away staring at the ceiling, and a month later I didn't want to come home.",
  "[f:Honestly, the thing that helped me most was] saying yes to every invitation in the first fortnight, even the boring ones, [c:because] that's when everyone is looking for friends. [d:On top of that,] joining a club gives you the same faces every week, so conversations start by themselves.",
  "[c:Before you go,] try reading the local news online and practising ordinary things, like ordering food or asking for directions. [f:It might feel scary but it's worth a shot]. And arrange a regular video call with your family, [c:so that] you're not waiting by your phone every evening.",
  "[f:You'll figure it out, I know you will.] [f:Here if you need to talk.] [f:Take care,] Pedro"],
}

B['informal-email-5'] = {
 'good': [
  "[g:Hi Ana,] [f:I'm writing to sort out] [f:our plans for] that day trip to Sintra! [f:I'm free most of] next weekend, and the forecast says it will be sunny but not too hot.",
  "[f:How about we meet on] Saturday at nine at Rossio station? Rossio is right in the centre, so [f:it's really easy to get to from yours]. The 9:20 train gets in before ten, so we could see the palace in the morning and the old town after lunch.",
  "[d:Also,] if you'd rather avoid the crowds, we could take the bus to the coast and walk to Cabo da Roca instead, the most westerly point in Europe. [f:We could always change it if that's tricky], as Sunday works for me too.",
  "[f:Just let me know what suits you best] and [f:I'll book it once you confirm]. [f:Can't wait to catch up.] [f:See you soon!] [f:Cheers,] Joana"],
 'excellent': [
  "[g:Hi Ana,] I'm [f:just tying up the details for] our Sintra trip! [f:Does] next Saturday [f:suit you, or would another day be easier?]",
  "My plan is to catch the 9:20 train from Rossio, which gets in just before ten, [c:so] we'd beat the tour buses to the palace. After that, we could wander through the old town and have lunch at that tiny café near the square, the one with the famous pastries. [c:If] we still have energy, there's a lovely path through the woods up to the Moorish castle.",
  "[d:Oh, and] if you're tired of crowds, we could take the bus to the coast and walk from Cabo da Roca instead: [o:I reckon] the views would be just as good. [f:I don't mind coming to you if that's easier], and we could travel together.",
  "[f:Give me a shout if you need to change anything], and [f:I'll book it once you confirm]. [f:It's been way too long!] [f:All the best,] Joana"],
}
