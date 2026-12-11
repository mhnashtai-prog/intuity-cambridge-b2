# Good (Band 4) and Excellent (Band 5) answers, essays 1-9. Read by tools/build-essay-bands.py.
# Markup: [d:...] signpost or background card, [o:...] view or stance card, [f:...] aim, key or verdict card,
# [c:...] a support move (reason, example, result, contrast, compare). Every [d:], [o:] and [f:] phrase must
# come from skills/writing/essays/data/essay-cards-models.json; the builder checks it.
B = {}

B['life-better-today'] = {
 'good': [
  "[d:In recent years,] the way we live has changed faster than ever. [f:This essay will argue that] life today is better than it was a hundred years ago.",
  "[d:To begin with,] [f:the most important point is that] we are much healthier. Doctors can now prevent or cure illnesses that once killed millions, [c:so] most people live well into old age.",
  "[d:In addition,] [f:another key point is that] we have far more ways to enjoy ourselves. Films, music and games are available at any time, [c:whereas] a century ago many families had only a radio.",
  "[d:What is more,] [f:a further reason is that] technology has changed the way we communicate. [c:For instance,] families can video call relatives on the other side of the world every day.",
  "[d:All things considered,] [o:I am convinced that] life is better today. We live longer, we have more fun and we stay in touch more easily than ever before."],
 'excellent': [
  "[d:It is widely recognised that] daily life has changed enormously over the last century. [f:I will set out the reasons why I believe that] those changes have made it better, [c:even though] not everything modern is an improvement.",
  "[d:In the first place,] [f:the most important point is that] we are healthier than ever. Vaccines have almost wiped out diseases such as polio, and illnesses that were once deadly can now be cured. [c:As a result,] most of us can expect to live into our eighties.",
  "[d:Apart from that,] [f:another key point is that] our free time is far richer. A teenager today can choose from thousands of films, songs and games, [c:while] their great-grandparents had to make their own fun after a long day's work.",
  "[d:Besides,] [f:equally important is the fact that] distance no longer separates people. [c:Although] too much screen time can be a problem, a video call lets a family see a grandparent abroad every evening.",
  "[d:Overall,] [o:it seems clear to me that] the benefits of modern life far outweigh its problems. We live longer, enjoy more and stay closer to the people we love."],
}

B['work-money-enjoyment'] = {
 'good': [
  "[d:These days,] many young people have to choose between a well-paid career and a job they love. [f:It is worth weighing up the advantages and disadvantages of] each choice.",
  "[d:To begin with,] [f:the main argument in favour of] a high salary is that we spend so much time at work. If we give a third of our lives to a job, it seems fair that it should pay well, [c:so] we can afford a comfortable home and holidays.",
  "[d:On the other hand,] [f:one serious drawback of] focusing only on money is that the type of work matters every single day. A boring or stressful job can make even a big salary feel worthless.",
  "[d:What is more,] [f:a major drawback of] chasing a high salary is the damage it can do to our mental health. People who enjoy their work tend to be calmer at home, [c:whereas] those who feel trapped often suffer from stress.",
  "[d:On balance,] [o:it seems to me that] enjoying your job matters more than earning a lot. Ideally, of course, we would find work we love that also pays fairly."],
 'excellent': [
  "[c:While it is true that] money pays the bills, [d:few issues attract as much attention as] the search for a job that also makes us happy. [f:The question is whether] a high salary [f:outweighs] the pleasure of enjoying what we do.",
  "[d:In the first place,] [f:a key strength of] a well-paid job is that it rewards the hours we put in. Most adults spend around a third of their lives at work, [c:so] a good salary can turn those hours into a secure home, holidays and savings.",
  "[d:That being said,] [f:the obvious drawback of] choosing money alone is that the work itself does not change. Eight hours a day of tasks we find boring can slowly drain our energy, [c:however] much we are paid.",
  "[d:Besides,] [f:a significant downside of] an unfulfilling job is its effect on mental health. [c:In contrast,] people who love their jobs often find that a modest salary is enough.",
  "[d:On the whole,] [o:as far as I can judge,] [f:the advantages of] loving your job [f:are more significant than its drawbacks.] Money matters, but only work worth doing makes the long hours worthwhile."],
}

B['endangered-animals'] = {
 'good': [
  "[d:Nowadays,] more and more animals are in danger of disappearing for ever. [f:This essay will argue that] we should do everything possible to save them.",
  "[d:To begin with,] [f:the most important point is that] some of the world's best-known animals are close to extinction. Tigers and orangutans lose part of their forests every year, [c:so] their numbers keep falling.",
  "[d:In addition,] [f:my second main reason is that] once a species has gone, it can never come back. No amount of money will ever bring back the dodo, [c:which is why] we must act before it is too late.",
  "[d:What is more,] [f:another key point is that] every species helps to keep nature in balance. [c:For example,] without bees, many of the plants we eat would not be pollinated.",
  "[d:In conclusion,] [o:I firmly believe that] saving endangered animals should be a priority. When we protect them, we also protect the world we depend on."],
 'excellent': [
  "[c:Given that] scientists warn of a million species at risk, [d:people are increasingly concerned about] the future of wildlife. [f:This essay will make clear where I stand on] saving endangered animals: we should do everything we can.",
  "[d:For one thing,] [f:the most important point is that] the animals in danger are not only rare insects but famous creatures such as tigers and orangutans. Their forests are being cut down for farmland, [c:so] they are running out of space to live.",
  "[d:In addition,] [f:my second main reason is that] extinction is permanent. A forest can be replanted and a river can be cleaned, but a lost species is gone for ever, [c:just as] the dodo has been for three hundred years.",
  "[d:What is more,] [f:equally important is the fact that] nature works as one system. [c:If] bees disappeared, for instance, many fruit and vegetable crops would fail, which shows that saving animals is also about saving ourselves.",
  "[d:All in all,] [o:I am convinced that] protecting endangered animals [f:deserves strong support.] [c:Although] it costs money, the price of doing nothing would be far higher."],
}

B['friends-vs-family'] = {
 'good': [
  "[d:It is often argued that] friends are the family we choose. [f:It is worth weighing up the advantages and disadvantages of] relying on friends or on family.",
  "[d:To begin with,] [f:the main advantage of] friends is that we enjoy ourselves most with them. We choose friends who share our interests, [c:so] free time with them is usually great fun.",
  "[d:On the other hand,] [f:one serious drawback of] relying only on friends is that they may not be there when problems are serious. [c:For instance,] it is usually parents or brothers and sisters who help during an illness.",
  "[d:In addition,] what we need changes at different stages of life. Teenagers often put friends first, [c:while] adults with children of their own tend to value family more.",
  "[d:On balance,] [o:it seems to me that] family is more important. Friends make life more enjoyable, but family support lasts a lifetime."],
 'excellent': [
  "[c:Although] most of us need both, [d:few issues attract as much attention as] the question of who matters more in our lives. [f:It is worth weighing up the benefits and drawbacks of] friends and family.",
  "[d:For one thing,] [f:a key strength of] friendship is that we choose it. Friends share our music, our sport and our sense of humour, [c:which is why] the best weekends and holidays are often spent with them.",
  "[d:That being said,] [f:one serious limitation of] friendship is that it can change. People move away or grow apart, [c:whereas] family members are usually the ones who stay by our side through an illness or a crisis.",
  "[d:Besides,] our needs shift as we grow older. A fifteen-year-old may confide in friends rather than parents, but years later the same person often relies on family for help with a home or children.",
  "[d:All things considered,] [o:as far as I can judge,] family comes first, [c:although] life without friends would be far less fun. The ideal is a family we can count on and friends we can laugh with."],
}

B['environment-pollution'] = {
 'good': [
  "[d:People are increasingly concerned about] pollution, from dirty air to plastic in the sea. [f:This essay will suggest ways to address] the problem and explain why I believe it can be solved.",
  "[d:To begin with,] [f:a sensible solution would be to] improve public transport. If buses and trains were cheap and frequent, fewer people would drive, [c:so] the air in our cities would be cleaner.",
  "[d:In addition,] [f:a further step would be to] stop plastic from reaching rivers and seas. Many countries have banned single-use bags, [c:and as a result] far less waste ends up in the water.",
  "[d:What is more,] [f:the authorities could also help by] investing in renewable energy. Solar and wind power produce no harmful emissions, [c:unlike] coal and oil.",
  "[d:In conclusion,] [o:it seems clear that] [f:a combination of these solutions would greatly improve the situation.] Pollution can be solved, but only if governments and individuals act together."],
 'excellent': [
  "[d:Few issues attract as much attention as] pollution, [c:given that] it affects the air we breathe and the water we drink. [f:It is vital to explore practical solutions to] it, and I believe that most of them are within our reach.",
  "[d:In the first place,] [f:the most effective solution would be to] make public transport the easy choice. When a city offers cheap, frequent buses and safe cycle lanes, many drivers leave their cars at home, [c:so] traffic fumes fall quickly.",
  "[d:Furthermore,] [f:another way to address this would be to] keep plastic out of rivers and seas. Bans on single-use bags have already shown what is possible: in several countries, the number of bags found on beaches has dropped sharply.",
  "[d:Apart from that,] [f:a further key measure would be to] switch to renewable energy. [c:Although] solar panels and wind farms cost money to build, they produce clean power for decades and create jobs at the same time.",
  "[d:All in all,] [o:it is evident that] [f:real progress can be made with consistent effort.] The tools already exist; what we need now is the will to use them."],
}

B['protect-environment'] = {
 'good': [
  "[d:These days,] many people want to help the environment but do not know where to start. [f:This essay will suggest ways to address] this and show how much ordinary people can do.",
  "[d:To begin with,] [f:one effective way to deal with this is] to recycle as much as possible. Glass, paper and plastic can be used again, [c:so] less rubbish ends up in landfill.",
  "[d:In addition,] [f:another practical measure is] to walk or cycle for short journeys. Cars cause much of the pollution in our towns, [c:whereas] bikes are clean, cheap and healthy.",
  "[d:What is more,] [f:a further step would be to] save energy and water at home. [c:For instance,] switching off lights and taking shorter showers make a real difference when everyone does it.",
  "[d:In conclusion,] [o:it seems clear that] ordinary people can do a great deal. Millions of small changes really do add up."],
 'excellent': [
  "[c:Given that] governments often move slowly, [d:there is growing awareness of] what each of us can do for the planet. [f:This essay will suggest some practical ways to tackle] the problem at home and on the street.",
  "[d:For one thing,] [f:the best way to tackle this is] to treat rubbish as a resource. A glass bottle can be recycled again and again, [c:so] a family that sorts its waste can cut what it throws away by half.",
  "[d:What is more,] [f:another way to address this would be to] leave the car at home for short trips. Walking or cycling to school costs nothing, keeps us fit and keeps the air clean, which is why many towns now reward people who do it.",
  "[d:Besides,] [f:an additional solution would be to] use less energy and water. [c:Although] switching off a light seems a tiny act, when millions of homes do the same, power stations burn noticeably less fuel.",
  "[d:All things considered,] [o:it is evident that] individuals have real power. [f:Such steps would go a long way towards resolving] the problem, starting today."],
}

B['fashion-industry'] = {
 'good': [
  "[d:It is widely recognised that] fashion plays a huge part in modern life. [f:This essay will argue that] the industry has a mostly negative effect on people's lives.",
  "[d:To begin with,] [f:the most important point is that] fashion puts pressure on people to look perfect. Adverts show almost only thin, attractive models, [c:so] many teenagers feel bad about their own bodies.",
  "[d:In addition,] [f:another point that supports my view is that] trendy clothes are often very expensive. [c:For example,] some families spend far too much just to keep up with the latest styles.",
  "[d:What is more,] [f:a further reason is that] fast fashion damages the environment. Cheap clothes are thrown away after a few months, [c:and as a result] huge amounts end up in landfill.",
  "[d:In conclusion,] [o:I firmly believe that] the fashion industry does more harm than good. It affects our confidence, our money and our planet."],
 'excellent': [
  "[c:Although] clothes can be a fun way to express who we are, [d:people are increasingly concerned about] the influence of the fashion industry. [f:In this essay I will explain my opinion on] its effects, which I think are mostly harmful.",
  "[d:In the first place,] [f:my main argument is that] fashion sets impossible standards. Most models in adverts are tall and very thin, [c:so] young people who look different can start to feel there is something wrong with them.",
  "[d:Furthermore,] [f:an additional consideration is that] fashion can be very costly. Big brands charge high prices for their names, and the pressure to wear the right logo can turn a simple pair of trainers into a family argument.",
  "[d:Besides,] [f:equally important is the fact that] fast fashion harms the planet. Clothes are produced so cheaply that they are often worn only a few times, [c:whereas] a well-made jacket could last for years.",
  "[d:All in all,] [o:I am convinced that] the industry does more harm than good. Buying fewer, better clothes would protect our confidence, our money and the environment."],
}

B['learning-languages'] = {
 'good': [
  "[d:These days,] many students learn a foreign language mainly to pass an exam. [f:This essay will argue that] there are much better reasons to learn one.",
  "[d:To begin with,] [f:the most important point is that] learning a language can be a real pleasure. It opens the door to new films, books and music, [c:so] many teenagers learn English simply by watching series they love.",
  "[d:In addition,] [f:another key point is that] a new language is a rewarding personal challenge. Every step forward builds confidence, [c:and] a first real conversation abroad is an unforgettable moment.",
  "[d:What is more,] [f:a further reason is that] languages open up career opportunities. [c:For instance,] jobs in tourism and international business often require a second language.",
  "[d:In conclusion,] [o:I believe that] a language is worth learning for life, not just for a test. It brings pleasure, confidence and better jobs."],
 'excellent': [
  "[c:Since] exams are often the first reason students give, [d:it is often argued that] languages are just another school subject. [f:I intend to show that] they offer much more than a certificate.",
  "[d:For one thing,] [f:my strongest reason for believing this is that] a language brings pleasure. Someone who understands English can enjoy a song's lyrics or a film's jokes without waiting for subtitles, which turns study into entertainment.",
  "[d:What is more,] [f:another key argument is that] learning a language is a personal challenge worth taking on. [c:Although] the first months can feel slow, ordering a meal or making a friend abroad shows us how far we have come.",
  "[d:Apart from that,] [f:equally important is the fact that] languages widen our career choices. Employers in tourism, science and business value people who can work across borders, [c:so] a second language can open doors that would otherwise stay closed.",
  "[d:On the whole,] [o:I am convinced that] passing a test is the least important reason to learn a language. The real rewards last a lifetime."],
}

B['learning-history'] = {
 'good': [
  "[d:It is often argued that] schools should prepare students for the future, not the past. [f:This essay will argue that] everyone should still learn the history of their own country.",
  "[d:To begin with,] [f:the most important point is that] we can learn from the past. History shows the results of good and bad decisions, [c:so] studying past wars can help us avoid new ones.",
  "[d:However,] some people say we should focus on the future instead. [c:Yet] we cannot understand the present without knowing how we got here; many of today's borders, [c:for example,] were decided long ago.",
  "[d:What is more,] [f:another key point is that] history gives people a sense of national identity. It explains our traditions and values, [c:so] people feel more connected to their country.",
  "[d:In conclusion,] [o:I firmly believe that] everyone should learn their country's history. It teaches valuable lessons and helps us understand who we are."],
 'excellent': [
  "[c:As] technology changes the world so quickly, [d:it is often argued that] history is a luxury schools cannot afford. [f:This essay will make clear where I stand on] this: every pupil should learn the history of their own country.",
  "[d:In the first place,] [f:the central argument supporting my position is that] the past is the best teacher we have. Mistakes that led to wars have been made before, [c:so] people who know about them are less likely to repeat them.",
  "[d:That being said,] it is true that young people will spend their lives in the future, not the past. [c:Even so,] the future grows out of the present, and today's borders, laws and conflicts only make sense once we know where they came from.",
  "[d:Besides,] [f:equally important is the fact that] history shapes who we are. Festivals, songs and even the food we eat often have roots in events from centuries ago, [c:which is why] learning about them helps people feel they belong.",
  "[d:All things considered,] [o:I am convinced that] history [f:deserves strong support] in every school. It helps us understand the present and choose a better future."],
}
