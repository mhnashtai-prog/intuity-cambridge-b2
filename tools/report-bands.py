"""The reports' Good (Band 4) and Excellent (Band 5) answers, written by hand (11 Dec 2026).

One section for each of the Pass answer's five headings, in its order (the headings are the Pass answer's own).
[a:] the aim or the method (span formal), [d:] a signpost and [o:] a view (span discourse), [f:] a hinge, key,
summary, stance or verdict (span discourse), [r:] a recommendation (span recommend), all from
skills/writing/reports/data/reports-cards-models.json; [c:] a support move, not checked. TYPE names the cards' type
whose hinges, aims and keys a report may use; the closing lines of every type are open to all.
tools/build-arr-bands.py checks them.
"""
TYPE = {'school-facilities': 'facilities', 'exchange-programme': 'course', 'sports-facilities': 'facilities',
        'school-trip': 'event', 'library-services': 'facilities', 'work-experience': 'course',
        'cafeteria-services': 'facilities', 'environmental-initiative': 'event', 'youth-club': 'facilities',
        'language-course': 'course'}
B = {}

B['school-facilities'] = {
 'good': [
  "[a:This report aims to provide a detailed summary of] the school's facilities and to recommend improvements. [a:The relevant information was gathered by means of a questionnaire.] Over 200 students took part.",
  "[d:There was general agreement that] [f:the facilities are, on the whole, of a reasonable standard]. Most classrooms are bright and clean, and students appreciate the new interactive whiteboards. [d:By far the best aspect is that] the sports hall was renovated last year and is now one of the best in the area.",
  "[d:One major concern expressed was that] the library is too small for the number of students who use it. [d:Less satisfactory, however, was the fact that] [f:some of the equipment is outdated and due for replacement], particularly in the computer room, where several machines no longer work.",
  "[r:One way to improve would be to] turn the empty room next to the library into a quiet study area. [r:In order to improve, I would strongly recommend] replacing the oldest computers before the next school year.",
  "[f:In summary, it can be concluded that] [f:modest improvements would make a real difference to users.]"],
 'excellent': [
  "[a:The purpose of this report is to examine] the school's facilities, [f:based on a survey of users,] and to recommend where investment is most needed. [a:The information was collected through a questionnaire conducted among] 214 students.",
  "[d:It was widely pointed out that] [f:the main areas are well maintained and welcoming]. Over three quarters rated the classrooms good or very good, largely thanks to the new interactive whiteboards. [d:The highlight, without doubt, was that] the renovated sports hall is now the best in the area.",
  "[d:The chief criticism, however, was that] [f:demand often exceeds the space available at peak times], especially in the library at lunchtime. [o:Many of those surveyed noted that] six of the twenty computers in the IT room no longer work, which makes research in class difficult.",
  "[r:If we were to act, one key recommendation would be to] convert the unused storeroom beside the library into a silent study area, which would add around thirty seats at little cost. [r:It is essential that we] also replace the faulty computers before the exams.",
  "[f:Taking everything into account, it seems clear that] [f:the facilities would benefit greatly from targeted investment.]"],
}

B['exchange-programme'] = {
 'good': [
  "[a:This report is an evaluation of] the recent two-week exchange programme in Spain and considers whether the school should continue it. [a:The findings are drawn from interviews and feedback obtained during] the visit.",
  "[d:It was felt that] the host families were friendly and the homes were comfortable. During the day, students attended lessons at the partner school and worked on group projects with Spanish classmates. [d:One positive aspect worth noting is that] there was a cultural visit almost every afternoon.",
  "[d:There was a broad consensus that] [f:the experience proved both enjoyable and useful]. Students had to speak Spanish at home, in shops and at school, so their confidence grew quickly. [o:It became clear that] many had also learned to be more independent.",
  "[f:It is strongly recommended that the school] continues the programme next year. [r:One way to improve would be to] include a few more free afternoons, so that students can explore the town with their partners.",
  "[f:The main conclusion to be drawn is that] [f:the experience was, overall, well worth the time.]"],
 'excellent': [
  "[a:The aim of this report is to describe and evaluate] last month's exchange with our partner school in Seville and to recommend whether it should continue. [a:This report draws on data collected over] the fortnight, including a questionnaire completed by all twenty-two participants.",
  "[d:It was widely pointed out that] the host families went out of their way to make students feel at home, with several organising weekend trips. Morning lessons were followed by afternoon projects in mixed groups, so students used Spanish for real purposes, not just in exercises.",
  "[d:The highlight, without doubt, was that] students' speaking improved faster than anyone had expected. [o:The findings suggest that] daily conversation with host families was the main reason: by the second week, most said they no longer translated in their heads. [o:Respondents indicated that] they had also become more independent.",
  "[f:I would strongly recommend that the organisers] keep the programme. [r:One way to improve would be to] prepare students with a short course in everyday phrases before departure, as the first days were the hardest.",
  "[f:To sum up, the findings clearly show that] [f:its strengths clearly outweigh the weaker areas.]"],
}

B['sports-facilities'] = {
 'good': [
  "[a:This report focuses on] the local sports centre and how it could better serve young people. [a:The information was collected through a survey conducted among] fifty teenagers who use the centre.",
  "[d:There was general agreement that] [f:the facilities are used regularly by a wide range of people]. The centre has a gym, a swimming pool and four courts. [d:One positive aspect worth noting is that] [f:staff on site are helpful and approachable].",
  "[d:One major concern expressed was that] [f:demand often exceeds the space available at peak times]. After school, the gym is so busy that teenagers often have to wait for equipment. [d:Less satisfactory, however, was the fact that] the changing rooms are small and in poor condition.",
  "[r:One way to improve would be to] keep the gym for under-18s for one hour every weekday afternoon. [r:In order to improve, I would strongly recommend] renovating the changing rooms and adding more lockers.",
  "[f:To sum up, the findings clearly show that] [f:addressing these shortcomings should be a priority.]"],
 'excellent': [
  "[a:This report aims to provide a summary regarding] the facilities at Riverside Sports Centre, [f:drawing on feedback gathered from staff and students,] and suggests changes that would benefit younger users.",
  "[d:It was generally agreed that] [f:the equipment provided is modern and reliable], particularly in the gym, which was refitted two years ago. With a pool, four courts and weekly classes such as climbing and kickboxing, [f:the facilities meet the basic needs of most users].",
  "[d:The chief criticism, however, was that] [f:opening hours are too limited to suit many users]: the centre closes at eight, just as many teenagers finish homework or training. [o:Respondents indicated that] the changing rooms were also a concern, with only one working shower in each.",
  "[r:If we were to act, one key recommendation would be to] extend opening hours until ten on weekdays, which would also spread out the after-school rush. [f:The most sensible step would be to] repair the showers immediately, since this requires little investment.",
  "[f:In conclusion, as can be seen from the findings,] [f:modest improvements would make a real difference to users.]"],
}

B['school-trip'] = {
 'good': [
  "[a:The purpose of this report is to examine] the recent school trip to London and to suggest improvements for future visits. [a:The relevant information was gathered by means of a questionnaire.]",
  "[d:It was generally agreed that] the youth hostel was clean and close to the centre. [d:One positive aspect worth noting is that] [f:the programme was varied and thoroughly enjoyable], with museum visits, a river cruise and a theatre trip.",
  "[d:The highlight, without doubt, was that] students loved the evening at the theatre. [d:One major concern expressed was that] [f:queues at peak moments caused some frustration], particularly at the Science Museum, where the group waited for over an hour.",
  "[r:One way to improve would be to] book museum tickets in advance. [r:In order to improve, I would strongly recommend] leaving more free time in the evenings.",
  "[f:In summary, it can be concluded that] [f:the event is well worth repeating in future.]"],
 'excellent': [
  "[a:This report is intended to give an overview of] last month's three-day trip to York and to recommend changes for next year. [a:The information was collected through a questionnaire conducted among] all forty students and four teachers.",
  "[d:There was a broad consensus that] the hostel, a converted Victorian school, was comfortable and well located. [d:What makes it so appealing is that] the activities balanced learning and fun: a guided walk along the city walls, a Viking museum and an evening ghost tour.",
  "[d:The highlight, without doubt, was that] the ghost tour brought the city's history to life, and over 90% rated it excellent. [d:Less satisfactory, however, was the fact that] the five-hour coach journey left students exhausted. As a result, the first afternoon's museum visit was largely wasted.",
  "[r:One way to improve would be to] travel by train, which would cut the journey by two hours. [f:One clear recommendation would be to] move the museum visit to the second morning, when students are rested.",
  "[f:To sum up, the findings clearly show that] [f:a few adjustments would make it even more successful.]"],
}

B['library-services'] = {
 'good': [
  "[a:The aim of this report is to describe and evaluate] the school library's services and to recommend changes. [a:The information was collected through a survey conducted among] eighty students.",
  "[d:It was generally agreed that] [f:the main areas are well maintained and welcoming]. The library is open from 8.30 a.m. to 4.30 p.m. and offers books, computers and printing. [d:By far the best aspect is that] the librarian runs research workshops for older students.",
  "[d:The chief criticism, however, was that] [f:opening hours are too limited to suit many users]. [o:Many of those surveyed noted that] there is nowhere quiet to study after 4.30, especially during exams. [o:It was widely reported that] the book collection is also rather old.",
  "[f:One clear recommendation would be to] stay open until 6 p.m. during exam periods. [r:One way to improve would be to] ask students which new books they would like the library to buy.",
  "[f:The main conclusion to be drawn is that] [f:the strengths outweigh the weaknesses, which are easily remedied.]"],
 'excellent': [
  "[a:The purpose of this report is to examine] how well the school library meets students' needs, [f:using data collected over the past term,] and to propose improvements. [a:The relevant information was gathered by means of a questionnaire.]",
  "[d:It was widely pointed out that] the library is the calmest place in the school, and its online catalogue makes it easy to reserve books from home. [d:The highlight, without doubt, was that] the librarian's weekly research clinic helped many older students with their projects.",
  "[d:Less satisfactory, however, was the fact that] the library closes at 4.30, [o:given that] most students are in clubs or lessons until four. [d:One major concern expressed was that] seats run out completely during exam weeks, so some students end up revising in corridors.",
  "[r:If we were to act, one key recommendation would be to] open until 6 p.m. three days a week, with older students as trained volunteers. [r:In order to improve, I would strongly recommend] borrowing tables and chairs from the empty classrooms nearby during exam periods.",
  "[f:Taking everything into account, it seems clear that] [f:modest improvements would make a real difference to users.]"],
}

B['work-experience'] = {
 'good': [
  "[a:The purpose of this report is to examine] my work experience placement and to recommend whether it should continue. [a:The report is based on my personal views and experience.]",
  "The placement took place at a small travel agency in the town centre. [d:It was felt that] the staff were patient and happy to answer my questions. My tasks included answering the phone, updating the website and helping customers choose holidays.",
  "[d:By far the best aspect is that] I learned to speak confidently to customers. [o:It became clear that] I had also improved my organisation, because I had to finish several tasks before the end of each day.",
  "[f:I would strongly recommend that the organisers] keep this placement for future students. [r:One way to improve would be to] give students a short list of goals on their first day.",
  "[f:In conclusion, as can be seen from the findings,] [f:the experience was, overall, well worth the time.]"],
 'excellent': [
  "[a:This report is intended to give an overview of] my two-week placement at Horizon Travel and to recommend whether the school should continue to use it. [a:The report is based on my personal views and experience.]",
  "Horizon Travel is a family-run agency with six employees. [d:It was generally agreed that] trainees are treated as part of the team: within two days, I was answering customer emails, updating holiday offers online and preparing information packs for school groups.",
  "[d:The highlight, without doubt, was that] I had to deal with real customers, including one whose flight had been cancelled. Handling that calmly taught me more about communication than any classroom role-play. [o:It became clear that] I had also learned to prioritise, since several tasks always arrived at once.",
  "[f:It is strongly recommended that the school] continues the placement. [r:One way to improve would be to] arrange a short visit before the placement begins, so that students know what to expect and feel less nervous on the first morning.",
  "[f:To sum up, the findings clearly show that] [f:its strengths clearly outweigh the weaker areas.]"],
}

B['cafeteria-services'] = {
 'good': [
  "[a:This report focuses on] the school cafeteria and suggests ways to improve it. [a:The information was collected through a survey conducted among] 120 students.",
  "[d:There was a broad consensus that] the food is cheap and the staff are friendly. Every day there is a choice of two hot meals, a vegetarian option, sandwiches and fruit. [d:One positive aspect worth noting is that] prices have not risen this year.",
  "[d:By far the worst aspect, however, is that] students wait up to twenty minutes in the lunchtime queue. [d:One major concern expressed was that] [f:demand often exceeds the space available at peak times], so there are not enough tables.",
  "[r:One way to improve would be to] open a second serving counter for sandwiches and snacks. [r:In order to improve, I would strongly recommend] staggering lunch times by year group.",
  "[f:In summary, it can be concluded that] [f:addressing these shortcomings should be a priority.]"],
 'excellent': [
  "[a:The main objective of this report is to assess] the school cafeteria, [f:drawing on feedback gathered from staff and students,] and to recommend practical improvements. [a:The relevant information was gathered by means of a questionnaire.]",
  "[d:It was generally agreed that] the cafeteria offers good value, with a hot meal costing less than three euros. [d:What makes it so appealing is that] the menu changes daily and always includes a vegetarian dish. [o:Many of those surveyed noted that] the kitchen staff know students by name.",
  "[d:The chief criticism, however, was that] all year groups eat between 1 and 1.30, so queues stretch into the corridor and popular dishes run out before the last students are served. [d:Less satisfactory, however, was the fact that] the seating area holds only 150 people, [o:considering that] over 400 students use it.",
  "[r:If we were to act, one key recommendation would be to] split lunch into two sittings, which would halve the queue. [f:The most sensible step would be to] add a grab-and-go counter for sandwiches and fruit.",
  "[f:The main conclusion to be drawn is that] [f:the facilities would benefit greatly from targeted investment.]"],
}

B['environmental-initiative'] = {
 'good': [
  "[a:The aim of this report is to describe and evaluate] the school's recent environmental project and to recommend whether similar projects should be organised. [a:The information was collected through a survey conducted among] students and teachers.",
  "The project included a recycling campaign, a clean-up day at the local park and a poster competition. [d:It was widely pointed out that] [f:the event attracted a large and varied audience], with students from every year group taking part.",
  "[d:The highlight, without doubt, was that] students collected more than forty bags of rubbish in one afternoon. [d:Less satisfactory, however, was the fact that] [f:information and signposting on the day were unclear], so some groups did not know where to meet.",
  "[f:One clear recommendation would be to] organise a similar project every term. [r:One way to improve would be to] give each class a leader responsible for information on the day.",
  "[f:To sum up, the findings clearly show that] [f:the event is well worth repeating in future.]"],
 'excellent': [
  "[a:This report aims to provide a summary regarding] Green Week, the school's first environmental project, and to recommend whether it should become a regular event. [a:This report draws on data collected over] the week through questionnaires and interviews.",
  "[d:There was general agreement that] [f:the programme was varied and thoroughly enjoyable]: classes competed to recycle the most, volunteers cleaned up the riverbank, and younger students designed posters for the canteen. [o:It was widely reported that] around 80% of students took part in at least one activity.",
  "[d:What makes it so appealing is that] the results were visible: the amount of rubbish the school sent to landfill fell by a third during the week. [d:One major concern expressed was that] some recycling bins were left full for days, which discouraged students from sorting their waste correctly.",
  "[f:It is strongly recommended that the organisers] repeat the project every year. [r:In order to improve, I would strongly recommend] creating a student eco-team to check and empty the bins daily.",
  "[f:Taking everything into account, it seems clear that] [f:the organisers should build on what worked so well.]"],
}

B['youth-club'] = {
 'good': [
  "[a:This report focuses on] the local youth club and suggests how it could be improved. [a:The relevant information was gathered by means of a questionnaire.]",
  "The club opens four evenings a week and offers table tennis, board games, a small café and occasional workshops. [d:It was felt that] [f:the space is conveniently located and easy to access], as it is next to the bus station.",
  "[d:By far the best aspect is that] [f:staff on site are helpful and approachable]. [d:One major concern expressed was that] there is little for older teenagers to do, so many stop coming after the age of fifteen.",
  "[r:One way to improve would be to] offer activities for older members, such as music workshops or a film club. [r:In order to improve, I would strongly recommend] asking members to help plan the programme.",
  "[f:The main conclusion to be drawn is that] [f:modest improvements would make a real difference to users.]"],
 'excellent': [
  "[a:The purpose of this report is to examine] the local youth club, [f:based on personal observation and interviews,] and to recommend changes that would attract a wider range of teenagers.",
  "[d:It was generally agreed that] [f:the facilities play an important role in daily life here]. The club offers table tennis, a games room and a café, and runs a cooking workshop once a month, all free of charge.",
  "[d:What makes it so appealing is that] it is relaxed and welcoming: [o:many of those surveyed noted that] the youth workers listen without judging. [d:It is, in some respects, far from ideal, given that] the activities are aimed mainly at younger members. As a result, most teenagers stop attending at around sixteen, just when they need it most.",
  "[r:If we were to act, one key recommendation would be to] launch evening sessions for over-15s, such as music production or a homework café. [r:It is essential that we] also set up a members' committee, so that young people help decide what the club offers.",
  "[f:In conclusion, as can be seen from the findings,] [f:the strengths outweigh the weaknesses, which are easily remedied.]"],
}

B['language-course'] = {
 'good': [
  "[a:This report is an assessment of] the summer language course and suggests improvements for next year. [a:The information was collected through a questionnaire conducted among] all thirty students.",
  "[d:It was generally agreed that] [f:the teaching was of a consistently high standard]. Each day began with grammar, followed by speaking practice in pairs and a short writing task. [d:One positive aspect worth noting is that] the teachers corrected homework quickly.",
  "[d:The highlight, without doubt, was that] students' speaking improved noticeably. [d:Less satisfactory, however, was the fact that] [f:some of the materials were in need of updating], and several students found the course book boring.",
  "[r:One way to improve would be to] add videos and podcasts to the lessons. [r:In order to improve, I would strongly recommend] including a group project in the second week.",
  "[f:To sum up, the findings clearly show that] [f:a few improvements would make it excellent.]"],
 'excellent': [
  "[a:This report aims to provide a detailed summary of] the three-week summer course, [f:drawing on feedback from fellow participants,] and suggests how future courses could be improved.",
  "[d:There was a broad consensus that] [f:the tutors were knowledgeable and supportive]. Mornings were spent on grammar and vocabulary, while afternoons focused on speaking through role-plays and debates, which most students found the most useful part of the day.",
  "[d:By far the best aspect is that] confidence grew quickly: by the end, nearly every student felt able to hold a ten-minute conversation. [d:Less satisfactory, however, was the fact that] [f:the pace felt rather rushed in places], particularly in the grammar sessions. [o:Respondents indicated that] the course book's texts also felt dated.",
  "[f:I would strongly recommend that the organisers] replace some course book units with authentic materials such as podcasts and news articles. [r:One way to improve would be to] spread the grammar over the whole course, so that each point has time to sink in.",
  "[f:In summary, it can be concluded that] [f:the course can be recommended, with minor reservations.]"],
}
