# Five teenage essay questions (12 Dec 2026). They take the places of five adult ones (salary or enjoyment,
# footballers' pay, self-employment, the gap year, working from home), each in the same place and of the same type
# (four For & Against, one Opinion), so the bank keeps its balance. The owner, after the second assessment:
# "So what is missing" → "Yes go ahead" (five teen essay questions, our own wording).
# Read by tools/add-teen-essays.py, which writes every essay data file from this one; Good and Excellent are in
# tools/essay-bands-4.py, checked by tools/build-essay-bands.py like the rest.
# Markup as in essay-bands-*.py: [d:...] discourse, [f:...] frame, [o:...] opinion, [c:...] causal.

REPLACE = {  # old id → new id
    'work-money-enjoyment': 'school-uniform',
    'sports-money': 'phones-school',
    'self-employment': 'city-countryside',
    'gap-year': 'part-time-jobs',
    'work-from-home': 'homework',
}

E = {}

E['school-uniform'] = dict(
    title='School Uniforms', topic='Education and School Life', short='School Uniforms', wtopic='School',
    essayType='For & Against', type='for-against',
    context='In your English class you have been talking about school rules. Now, your English teacher has asked you to write an essay.',
    question='Is it a good idea for all students to wear a school uniform?',
    notes=['feeling equal', 'expressing yourself', 'saving time in the morning'],
    ideas=['saving time in the morning', 'the cost for families', 'school pride', 'comfort'],
    topicShort='school uniforms', topicPhrase='making every student wear a school uniform',
    related=['school', 'rules', 'fashion', 'identity'],
    claim='school uniforms make students more equal', counterpoint='uniforms stop young people expressing who they are',
    guided=[
        "[d:Few people would deny that] school uniforms are a hot topic among teenagers. [f:It is worth weighing up whether] it is a good idea for all students to wear one.",
        "[d:Firstly,] [f:the main advantage of] a uniform is that it helps everyone feel equal. [c:This is because] nobody can tell whose family has more money. [d:For example], a student in cheap shoes looks the same as one in designer trainers.",
        "[d:On the other hand,] [f:one serious drawback of] uniforms is that they stop young people expressing themselves. [c:The main reason is that] clothes are an important way to show who you are. [d:For instance], many teenagers feel bored and invisible in the same grey jumper every day.",
        "[d:Finally,] [f:another key point is that] a uniform saves time in the morning. [c:After all,] there is no need to decide what to wear before school. [c:As a result], students can get a few extra minutes of sleep.",
        "[d:On balance,] [o:I believe that] uniforms are a good idea, especially if schools let students choose some details, such as a scarf or a badge."],
    default=[
        "[d:In recent times], there has been a lively debate about whether students should wear school uniforms. [d:It is widely recognised that] uniforms have both supporters and critics. [f:It is vital that we analyse the pros and cons of] making them compulsory for everyone.",
        "[f:One positive aspect of] a uniform is that it creates a sense of equality. [c:This is because] expensive brands disappear from the classroom. [d:For example], students from poorer families are less likely to be teased about their clothes. [c:As a result], bullying can decrease.",
        "[o:While there are many advantages], uniforms limit personal expression. [f:The key disadvantage] is that teenagers cannot show their personality through what they wear. [d:For instance], a creative student may feel that a plain blazer hides who they really are.",
        "[d:In addition], a uniform makes mornings much simpler. [c:This is because] students do not waste time choosing an outfit. [c:Consequently], they arrive at school calmer and on time.",
        "[d:In conclusion], [o:I believe that] uniforms do more good than harm. Allowing a little personal choice would make them even better."],
    alternative1=[
        "[d:Nowadays], most schools in many countries ask students to wear a uniform. [d:It is a well-established fact that] this rule divides opinion among pupils and parents. [f:It is worth weighing up the advantages and disadvantages of] this tradition.",
        "[f:The main argument in favour of] uniforms is that they make everyone look equal. [c:This is because] nobody can show off expensive clothes. [d:To illustrate], a pupil whose parents cannot afford designer labels will not stand out. [c:Therefore], there is less pressure to follow fashion.",
        "[o:Despite these benefits], uniforms can feel like a restriction. [f:The argument against] them is that teenagers need to express their identity. [d:As an example], some students love bright colours or unusual styles that show their mood.",
        "[d:Moreover], uniforms are practical. [c:Since] the outfit is already decided, getting ready takes only a few minutes. [c:Thus], mornings become less stressful for the whole family.",
        "[d:To sum up], [o:in my view], school uniforms are a sensible idea, as long as students have some freedom to add personal touches."],
    alternative2=[
        "[d:Over recent years], school uniforms have been discussed more than ever. [d:Few people would deny that] they affect how students feel about school. [f:It is vitally important to consider] what uniforms offer and what problems they create.",
        "[f:A major benefit of] a uniform is equality. [c:This is because] every student looks the same, whatever their family can afford. [d:For example], nobody is judged for wearing old trainers. [c:Thus], students can focus on learning rather than on appearance.",
        "[o:Although uniforms have benefits], they take away a chance for self-expression. [f:The obvious drawback of] a uniform is that it makes everyone look identical. [d:For instance], students who love fashion may feel frustrated.",
        "[d:Furthermore], a uniform saves precious time. [d:For instance], nobody has to stand in front of the wardrobe for twenty minutes. [c:As a consequence], students are more likely to arrive on time.",
        "[d:On the whole], [o:I am convinced that] uniforms are worth keeping, although schools should allow small personal details."],
    skeleton=[
        ('P1: INTRO', [('(context)', 'lively «debate» about uniforms'), ('(debate)', 'supporters and critics'), ('⚖️', 'analyse pros and cons', 'contrast')]),
        ('P2: ADVANTAGE - EQUALITY', [('💡', 'main advantage: everyone feels equal'), ('↳', 'expensive brands «disappear»', 'reason'), ('→', 'poorer students less teased', 'example'), ('∵', 'bullying can «decrease»', 'result')]),
        ('P3: DISADVANTAGE - SELF-EXPRESSION', [('💡', 'key disadvantage: no personal expression'), ('↳', 'cannot «show» personality through clothes', 'reason'), ('→', 'plain blazer «hides» a creative student', 'example')]),
        ('P4: SAVING TIME', [('💡', 'mornings much simpler'), ('↳', 'no time «wasted» choosing an outfit', 'reason'), ('∵', 'arrive calmer and on time', 'result')]),
        ('P5: CONCLUSION', [('📝', 'uniforms do more good than harm'), ('✓', 'a little personal «choice» even better')])],
    plan=['Introduction', 'Equality', 'Self-Expression', 'Saving Time', 'Conclusion'],
    verbs=['disappear', 'decrease', 'hides', 'show', 'wasted'],
)

E['phones-school'] = dict(
    title='Mobile Phones at School', topic='Technology and School Life', short='Mobile Phones at School', wtopic='Technology',
    essayType='Opinion', type='opinion',
    context='In your English class you have been talking about technology at school. Now, your English teacher has asked you to write an essay.',
    question="'Mobile phones should not be allowed in schools.' Do you agree?",
    notes=['concentrating in lessons', 'contacting parents', 'spending breaktime with friends'],
    ideas=['spending breaktime with friends', 'cheating in tests', 'using phones for research', 'cyberbullying'],
    topicShort='mobile phones at school', topicPhrase='banning mobile phones in schools',
    related=['technology', 'school', 'friendship', 'safety'],
    claim='phones distract students in class', counterpoint='students need to be able to contact their parents',
    guided=[
        "[d:Few people would deny that] mobile phones have become part of every teenager's life. [f:In this essay I will explain why I believe that] they should not be allowed in schools.",
        "[d:Firstly,] [f:the most important reason is that] phones make it hard to concentrate in lessons. [c:This is because] every message pulls students' attention away from the teacher. [d:For example], a single buzz during a maths test can break anyone's focus.",
        "[d:On the other hand,] [f:one serious argument against a ban is that] students need to contact their parents. [c:The main reason is that] plans can change at the last minute. [d:However], schools can let students hand in their phones and collect them after lessons.",
        "[d:Finally,] [f:another key point is that] without phones, students talk to each other at break. [c:After all,] friendships grow face to face, not only online. [d:For instance], a phone-free playground is usually full of games and conversation.",
        "[d:All things considered,] [o:I firmly believe that] phones should be kept out of schools, as long as students can still reach their families when they really need to."],
    default=[
        "[d:It is common knowledge that] smartphones play a huge role in the lives of young people. [f:I intend to set out my personal view of] whether they should be banned in schools. [o:It seems clear to me that] they should.",
        "[f:What matters most to me is that] phones are a constant distraction in class. [c:This is because] students find it almost impossible to ignore a notification. [d:For instance], many pupils check social media under their desks instead of listening. [c:As a result], they miss important explanations.",
        "[f:I also feel strongly that] breaktime is better without screens. [c:The main reason is that] students actually talk, laugh and play together when phones are put away. [d:For example], friends without phones soon start a game of football.",
        "[d:Nevertheless], [o:some argue that] students must be able to contact their parents. [o:While I understand this concern], a simple solution exists. [d:For example], phones can be kept in the school office and used in an emergency.",
        "[d:To sum up], [o:I strongly believe] phones should not be allowed during the school day. Better concentration and real friendships are worth it."],
    alternative1=[
        "[d:Nowadays], almost every teenager carries a smartphone everywhere, including to school. [d:It is often argued that] these devices do more harm than good in the classroom. [f:This essay will argue that] phones should not be allowed in schools.",
        "[f:My main argument is that] phones damage concentration. [c:This is because] games, chats and videos are always just one tap away. [d:To illustrate], a student who receives a message during a lesson will probably think about it for several minutes. [c:Consequently], learning suffers.",
        "[f:Another point that supports my view is that] phones can make breaktime lonely. [d:For instance], groups of friends often sit together in silence, each staring at a screen. [c:Therefore], banning phones encourages real conversation.",
        "[o:Admittedly], parents want to be able to reach their children. [d:However], the school office can always pass on an urgent message, [c:so] this problem is easy to solve.",
        "[d:In conclusion], [o:in my view], schools should be phone-free zones, for the sake of both learning and friendship."],
    alternative2=[
        "[d:Over recent years], mobile phones have become a serious issue for schools. [d:Few people would deny that] they bring both benefits and problems. [f:I would like to present my views on] whether they should be banned.",
        "[f:The main reason I hold this view is that] phones stop students from concentrating. [c:This is because] the temptation to check them is extremely strong. [d:For example], even a phone lying silently on the desk can distract its owner. [c:Thus], putting phones away helps students focus on the lesson.",
        "[f:Equally important is the fact that] breaktime should be about people, not screens. [d:For instance], playing a game or chatting with classmates builds friendships far better than scrolling.",
        "[d:Of course], [o:some people claim that] phones keep students safe because they can call home. [d:Yet] a short call from the school office is just as effective.",
        "[d:On the whole], [o:I am convinced that] phones should stay in bags or lockers during the school day. Students would concentrate better and enjoy their breaks more."],
    skeleton=[
        ('P1: INTRO', [('(context)', 'smartphones «play» a huge role'), ('(stance)', 'phones should be banned in schools')]),
        ('P2: REASON 1 - CONCENTRATION', [('💡', 'phones a constant distraction'), ('↳', 'impossible to «ignore» a notification', 'reason'), ('→', 'pupils check social media under desks', 'example'), ('∵', '«miss» important explanations', 'result')]),
        ('P3: REASON 2 - BREAKTIME', [('💡', 'breaktime better without screens'), ('↳', 'students talk, laugh and «play»', 'reason'), ('→', 'friends start a game of football', 'example')]),
        ('P4: COUNTER-ARGUMENT - PARENTS', [('💡', 'some say: must «contact» parents'), ('↳', 'a simple solution exists', 'contrast'), ('→', 'phones «kept» in the school office', 'example')]),
        ('P5: CONCLUSION', [('📝', 'phones not allowed during the school day'), ('✓', 'concentration and friendships «worth» it')])],
    plan=['Introduction', 'Concentration', 'Breaktime', 'Contacting Parents', 'Conclusion'],
    verbs=['play', 'ignore', 'miss', 'contact', 'kept'],
)

E['city-countryside'] = dict(
    title='City or Countryside', topic='Places and Lifestyle', short='City or Countryside', wtopic='People',
    essayType='For & Against', type='for-against',
    context='In your English class you have been talking about where people live. Now, your English teacher has asked you to write an essay.',
    question='Is it better for young people to grow up in a city or in the countryside?',
    notes=['things to do', 'safety and freedom', 'nature and clean air'],
    ideas=['nature and clean air', 'schools and opportunities', 'transport', 'making friends'],
    topicShort='growing up in a city or the countryside', topicPhrase='growing up in a city rather than in the countryside',
    related=['places', 'lifestyle', 'family', 'environment'],
    claim='cities offer young people more to do', counterpoint='the countryside gives children more freedom and a healthier life',
    guided=[
        "[d:Few people would deny that] where you grow up shapes who you become. [f:It is worth weighing up whether] it is better for young people to live in a city or in the countryside.",
        "[d:Firstly,] [f:the main advantage of] city life is that there is always something to do. [c:This is because] cinemas, sports centres and concerts are close by. [d:For example], teenagers can meet friends at a café without needing a lift.",
        "[d:On the other hand,] [f:one serious drawback of] cities is that they can feel less safe. [c:The main reason is that] busy roads and crowds worry many parents. [d:For instance], children in the countryside are often allowed to cycle or walk alone from a younger age.",
        "[d:Finally,] [f:another key point is that] the countryside offers nature and clean air. [c:After all,] fields and forests are perfect for exploring. [c:As a result], country children often spend more time outdoors and less time in front of screens.",
        "[d:On balance,] [o:I believe that] the countryside is the better place to grow up, although teenagers may miss the excitement of the city."],
    default=[
        "[d:In recent times], many families have had to choose between a city and the countryside. [d:There is a growing recognition that] both places have a strong influence on children. [f:It is vital that we analyse the pros and cons of] each.",
        "[f:One positive aspect of] city life is the huge range of activities. [c:This is because] museums, clubs and shops are only a short bus ride away. [d:For example], a teenager in a city can try climbing, drama and music in the same week. [c:As a result], new interests are easy to discover.",
        "[o:While there are many advantages], cities are less safe for young people. [f:The key disadvantage] is the heavy traffic. [d:For instance], parents in cities rarely let their children cycle to school alone. [c:Consequently], city teenagers often have less freedom.",
        "[d:In addition], the countryside offers fresh air and open spaces. [d:For example], children can build dens, climb trees and look after animals. [c:As a result], they tend to be fitter and more independent.",
        "[d:In conclusion], [o:I believe that] the countryside is a better place to grow up, but visits to the city can provide the excitement it lacks."],
    alternative1=[
        "[d:Nowadays], more than half of the world's population lives in towns and cities. [d:It is often argued that] this is the best environment for young people. [f:It is worth weighing up the advantages and disadvantages of] growing up in a city or in the countryside.",
        "[f:The main argument in favour of] cities is that they are full of opportunities. [c:This is because] there are far more schools, clubs and events. [d:To illustrate], a young musician can easily find a band or a teacher. [c:Therefore], talents are easier to develop.",
        "[o:Despite these benefits], city life has a darker side. [f:The argument against] it is that streets can be dangerous and crowded. [d:As an example], many city children are driven everywhere by their parents.",
        "[d:Moreover], the countryside is much healthier. [c:Since] the air is clean and nature is all around, children play outside far more. [c:Thus], they enjoy a calmer and more active childhood.",
        "[d:To sum up], [o:in my view], the countryside is the better choice for children, while the city suits older teenagers who want more to do."],
    alternative2=[
        "[d:Over recent years], the question of where to raise children has become more important. [d:Few people would deny that] cities and villages offer very different childhoods. [f:It is vitally important to consider] what each one offers young people.",
        "[f:A major benefit of] the city is entertainment. [c:This is because] there is always a film, a match or a concert nearby. [d:For example], friends can meet up after school without long journeys. [c:Thus], teenagers rarely feel bored.",
        "[o:Although city life has benefits], it offers young people less freedom. [f:The obvious drawback of] cities is traffic and crime. [d:For instance], parents may worry every time their child goes out alone.",
        "[d:Furthermore], the countryside brings children closer to nature. [d:For instance], they can walk in the woods or swim in a lake. [c:As a consequence], they often grow up healthier and more relaxed.",
        "[d:On the whole], [o:I am convinced that] the countryside offers a happier childhood, although teenagers might eventually want the energy of the city."],
    skeleton=[
        ('P1: INTRO', [('(context)', 'families «decide» city or countryside'), ('(impact)', 'strong influence on children'), ('⚖️', 'analyse pros and cons', 'contrast')]),
        ('P2: ADVANTAGE - THINGS TO DO', [('💡', 'city: huge range of activities'), ('↳', 'clubs and shops a short bus ride away', 'reason'), ('→', '«try» climbing, drama and music', 'example'), ('∵', '«discover» new interests', 'result')]),
        ('P3: DISADVANTAGE - SAFETY', [('💡', 'key disadvantage: cities less safe'), ('↳', 'heavy traffic', 'reason'), ('→', 'children rarely «cycle» alone', 'example'), ('∵', 'less freedom', 'result')]),
        ('P4: NATURE AND CLEAN AIR', [('💡', 'countryside: fresh air, open spaces'), ('→', '«build» dens, climb trees', 'example'), ('∵', 'fitter and more independent', 'result')]),
        ('P5: CONCLUSION', [('📝', 'countryside better for growing up'), ('✓', 'city visits «provide» excitement')])],
    plan=['Introduction', 'Things to Do', 'Safety and Freedom', 'Nature and Clean Air', 'Conclusion'],
    verbs=['decide', 'try', 'discover', 'cycle', 'build'],
)

E['part-time-jobs'] = dict(
    title='Part-time Jobs for Teenagers', topic='Work and School', short='Part-time Jobs', wtopic='Work',
    essayType='For & Against', type='for-against',
    context='In your English class you have been talking about teenagers and money. Now, your English teacher has asked you to write an essay.',
    question='Is it a good idea for teenagers to have a part-time job while they are still at school?',
    notes=['earning your own money', 'time for schoolwork', 'learning to be responsible'],
    ideas=['learning to be responsible', 'work experience for the future', 'meeting new people', 'feeling tired'],
    topicShort='part-time jobs for teenagers', topicPhrase='having a part-time job while still at school',
    related=['work', 'money', 'school', 'responsibility'],
    claim='a part-time job gives teenagers independence', counterpoint='working leaves less time for schoolwork',
    guided=[
        "[d:Few people would deny that] many teenagers would like to earn some money of their own. [f:It is worth weighing up whether] it is a good idea for students to have a part-time job while they are still at school.",
        "[d:Firstly,] [f:the main advantage of] a part-time job is that you earn your own money. [c:This is because] you no longer have to ask your parents for everything. [d:For example], a student who works on Saturdays can save up for a new phone or a holiday.",
        "[d:On the other hand,] [f:one serious drawback of] working is that it leaves less time for schoolwork. [c:The main reason is that] homework and revision need hours of attention. [d:For instance], a tired student may fall behind before important exams.",
        "[d:Finally,] [f:another key point is that] a job teaches responsibility. [c:After all,] employees must arrive on time and work hard. [c:As a result], young workers often become more organised and confident.",
        "[d:On balance,] [o:I believe that] a part-time job is a good idea, as long as it is only a few hours a week."],
    default=[
        "[d:In recent times], more and more teenagers have taken part-time jobs in shops, cafés and restaurants. [d:It is widely recognised that] working while studying has both positive and negative effects. [f:It is vital that we analyse the pros and cons of] this trend.",
        "[f:One positive aspect of] a part-time job is financial independence. [c:This is because] students can pay for their own clothes and outings. [d:For example], a teenager who babysits twice a week can buy concert tickets without asking anyone. [c:As a result], they learn the value of money.",
        "[o:While there are many advantages], a job can damage school results. [f:The key disadvantage] is that it takes time away from studying. [d:For instance], a student who works late on a school night will struggle to concentrate the next morning.",
        "[d:In addition], working teaches responsibility. [c:This is because] employees must be punctual and polite to customers. [c:Consequently], young workers develop skills that will help them in their future careers.",
        "[d:In conclusion], [o:I believe that] a small part-time job is a good idea, provided schoolwork always comes first."],
    alternative1=[
        "[d:Nowadays], it is common to see teenagers serving coffee or stacking shelves at the weekend. [d:It is often argued that] this experience is valuable. [f:It is worth weighing up the advantages and disadvantages of] working while still at school.",
        "[f:The main argument in favour of] a part-time job is the money. [c:This is because] having your own income gives you freedom. [d:To illustrate], a student can save for driving lessons or a trip with friends. [c:Therefore], they feel more independent.",
        "[o:Despite these benefits], jobs can harm students' education. [f:The argument against] them is that there are only so many hours in a day. [d:As an example], a teenager who works every evening may stop doing homework properly.",
        "[d:Moreover], a job builds character. [c:Since] workers must follow rules and deal with customers, they quickly become more mature. [c:Thus], they are better prepared for adult life.",
        "[d:To sum up], [o:in my view], a part-time job is worthwhile, but only if it fits around school."],
    alternative2=[
        "[d:Over recent years], part-time work has become increasingly popular among sixteen-year-olds. [d:Few people would deny that] it can change a young person's life. [f:It is vitally important to consider] both the benefits and the risks.",
        "[f:A major benefit of] a part-time job is earning money. [c:This is because] students can buy what they want without relying on their parents. [d:For example], many teenagers pay for their own hobbies, such as dance classes or football boots. [c:Thus], they learn to manage a budget.",
        "[o:Although working has benefits], it can leave students exhausted. [f:The obvious drawback of] a job is that study time is reduced. [d:For instance], revising for exams after a long shift is extremely difficult.",
        "[d:Furthermore], a job teaches responsibility. [d:For instance], workers must arrive on time and finish their tasks properly. [c:As a consequence], young people become more reliable.",
        "[d:On the whole], [o:I am convinced that] a part-time job is a good idea, as long as students limit their hours."],
    skeleton=[
        ('P1: INTRO', [('(context)', 'teenagers «work» in shops and cafés'), ('(impact)', 'positive and negative effects'), ('⚖️', 'analyse pros and cons', 'contrast')]),
        ('P2: ADVANTAGE - MONEY', [('💡', 'main advantage: financial independence'), ('↳', '«pay» for own clothes and outings', 'reason'), ('→', 'babysitting buys concert tickets', 'example'), ('∵', '«learn» the value of money', 'result')]),
        ('P3: DISADVANTAGE - SCHOOLWORK', [('💡', 'key disadvantage: less time to study'), ('↳', 'job «takes» time away', 'reason'), ('→', 'late shift, tired next morning', 'example')]),
        ('P4: RESPONSIBILITY', [('💡', 'working teaches responsibility'), ('↳', 'must be punctual and polite', 'reason'), ('∵', '«develop» skills for the future', 'result')]),
        ('P5: CONCLUSION', [('📝', 'a small job is a good idea'), ('✓', 'schoolwork always «comes» first')])],
    plan=['Introduction', 'Earning Money', 'Time for Schoolwork', 'Responsibility', 'Conclusion'],
    verbs=['work', 'pay', 'learn', 'takes', 'develop'],
)

E['homework'] = dict(
    title='Homework', topic='Education and School Life', short='Homework', wtopic='School',
    essayType='For & Against', type='for-against',
    context='In your English class you have been talking about school life. Now, your English teacher has asked you to write an essay.',
    question='Does homework do students more good than harm?',
    notes=['practising what you learn in class', 'time for hobbies and rest', 'learning to work alone'],
    ideas=['learning to work alone', 'stress and sleep', 'help from parents', 'preparing for exams'],
    topicShort='homework', topicPhrase='giving students homework',
    related=['school', 'learning', 'free time', 'stress'],
    claim='homework helps students remember what they learn', counterpoint='too much homework leaves no time for rest',
    guided=[
        "[d:Few people would deny that] homework is one of the least popular parts of school life. [f:It is worth weighing up whether] it really does students more good than harm.",
        "[d:Firstly,] [f:the main advantage of] homework is that students practise what they learn in class. [c:This is because] new information is quickly forgotten if it is not used. [d:For example], doing ten maths problems at home helps a new rule stick.",
        "[d:On the other hand,] [f:one serious drawback of] homework is that it leaves little time for hobbies and rest. [c:The main reason is that] students already spend six or seven hours a day at school. [d:For instance], a teenager with three hours of homework may have to give up sport or music.",
        "[d:Finally,] [f:another key point is that] homework teaches students to work alone. [c:After all,] there is no teacher at home to give the answers. [c:As a result], students learn to organise their time.",
        "[d:On balance,] [o:I believe that] homework is useful, but teachers should set short tasks that leave time for a life outside school."],
    default=[
        "[d:In recent times], there has been a heated debate about the amount of homework students receive. [d:There is a growing recognition that] it has both benefits and costs. [f:It is vital that we analyse the pros and cons of] homework.",
        "[f:One positive aspect of] homework is that it reinforces classroom learning. [c:This is because] practice turns new knowledge into real skill. [d:For example], learning new vocabulary at home makes it much easier to use in the next lesson. [c:As a result], students make faster progress.",
        "[o:While there are many advantages], too much homework can cause stress. [f:The key disadvantage] is that students lose time for hobbies, family and sleep. [d:For instance], many teenagers stay up late to finish assignments. [c:Consequently], they feel exhausted the following day.",
        "[d:In addition], homework develops independence. [c:This is because] students must plan their work without help. [c:As a result], they become better at managing their time.",
        "[d:In conclusion], [o:I believe that] homework does more good than harm, provided that the amount is reasonable."],
    alternative1=[
        "[d:Nowadays], students in many countries spend hours on homework every evening. [d:It is often argued that] this is essential for success. [f:It is worth weighing up the advantages and disadvantages of] giving students work to do at home.",
        "[f:The main argument in favour of] homework is that it helps students remember. [c:This is because] repeating something at home strengthens what was taught in class. [d:To illustrate], writing a short essay after a lesson on linking words makes them easier to use. [c:Therefore], skills improve steadily.",
        "[o:Despite these benefits], homework can take over young people's lives. [f:The argument against] it is that teenagers need free time to relax. [d:As an example], a student who never has time for football or friends may start to hate school.",
        "[d:Moreover], homework encourages self-discipline. [c:Since] nobody is watching, students must motivate themselves. [c:Thus], they develop habits that will help them in the future.",
        "[d:To sum up], [o:in my view], homework is valuable, but schools must make sure it does not become too much."],
    alternative2=[
        "[d:Over recent years], some schools have reduced homework or even stopped it completely. [d:Few people would deny that] this decision is controversial. [f:It is vitally important to consider] whether homework helps or harms students.",
        "[f:A major benefit of] homework is practice. [c:This is because] skills such as writing or solving equations only improve with repetition. [d:For example], students who review their notes at home usually understand the next lesson better. [c:Thus], homework supports learning.",
        "[o:Although homework has benefits], it can leave students with no time to rest. [f:The obvious drawback of] homework is stress. [d:For instance], a pile of assignments at the weekend can spoil time with family and friends.",
        "[d:Furthermore], homework prepares students for independent study. [d:For instance], university students must organise their own work. [c:As a consequence], learning to work alone early is a real advantage.",
        "[d:On the whole], [o:I am convinced that] homework does more good than harm, as long as teachers keep it short and useful."],
    skeleton=[
        ('P1: INTRO', [('(context)', 'heated «debate» about homework'), ('(impact)', 'benefits and costs'), ('⚖️', 'analyse pros and cons', 'contrast')]),
        ('P2: ADVANTAGE - PRACTICE', [('💡', 'main advantage: reinforces learning'), ('↳', 'practice «turns» knowledge into skill', 'reason'), ('→', 'vocabulary learnt at home', 'example'), ('∵', 'faster progress', 'result')]),
        ('P3: DISADVANTAGE - FREE TIME', [('💡', 'key disadvantage: stress'), ('↳', '«lose» time for hobbies and sleep', 'reason'), ('→', 'stay up late to finish', 'example'), ('∵', '«feel» exhausted next day', 'result')]),
        ('P4: WORKING ALONE', [('💡', 'homework develops independence'), ('↳', '«plan» work without help', 'reason'), ('∵', 'better at managing time', 'result')]),
        ('P5: CONCLUSION', [('📝', 'more good than harm'), ('✓', 'the amount must be «reasonable»')])],
    plan=['Introduction', 'Practice', 'Hobbies and Rest', 'Working Alone', 'Conclusion'],
    verbs=['turns', 'lose', 'feel', 'plan', 'debate'],
)

# Four questions written word for word, notes included, as Cambridge publishes them (handbook sample, teacher
# guide, lesson plans). Our own wording now; the notes keep their meaning, so every answer still covers them.
REWORD = {
    'endangered-animals': ("'Saving animals that are at risk of dying out should be one of our top priorities.' Do you agree?",
                           {'the kind of animals which are in danger': 'which animals are at risk',
                            'the reasons for protecting these animals': 'why protecting them matters'}),
    'environment-pollution': ('Pollution is harming the planet in every part of the world. Can anything really be done about it?',
                              {'transport': 'cars, planes and other transport', 'rivers and seas': 'dirty rivers and oceans'}),
    'fashion-industry': ("'The fashion industry does more harm than good.' Do you agree?",
                         {"whether people's appearance is important": 'how much looks really matter',
                          'the price of clothes': 'how much clothes cost'}),
    'learning-languages': ("'People learn foreign languages for many more reasons than passing exams.' Do you agree?",
                           {'pleasure': 'enjoyment', 'personal challenge': 'challenging yourself'}),
}
