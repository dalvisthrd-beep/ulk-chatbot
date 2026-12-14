from bot import ChatBot
T=[("hello, is anyone there?","greeting"),("heyy good afternoon","greeting"),("what's good","how_are_you"),
("I appreciate your help","thanks"),("alright goodbye then","goodbye"),("what are you exactly","bot_name"),
("which year did ulk start operating","founded"),("is ulk government owned","about"),("where can i find ulk","campuses"),
("give me the number to call","contact"),("what are the ulk core principles","values"),("what is the polytechnic trying to achieve","mission"),
("can i do an mba at ulk","masters_list"),("how many years to get a masters","durations_general"),
("what must i present to enrol for a bachelors","admission_ug"),("requirements for postgraduate studies","admission_masters"),
("iremobo equivalence for my diploma","equivalence"),("how much is the student card","registration_fee"),
("what is the price range of your courses","fees_overview"),("any refunds if i quit","refund"),
("where do i send the tuition money","bank"),("is there a place to read books on campus","library"),
("where will i sleep as a student","hostels"),("what is a0 level","upi_programmes"),("what does civil engineering department include","upi_departments"),
("tell me a funny joke please","joke"),("what is the stock price of apple","out_of_scope"),("how do i reach the campus by taxi","not_in_brochure"),
("how much for the bachelor of accounting in kigali evening","prog_fees"),("cost of mba human resource management","prog_fees"),
("how many years for the electronics and telecommunication advanced diploma","prog_duration"),
("can i study finance in gisenyi campus","prog_campus"),("tell me about the bachelor in international relations","prog_info"),
("which programme is the most affordable","fee_extremes"),("what subjects combos are in education","school_education"),
("do you teach law at ulk","prog_info"),("i would like to join the polytechnic what do i do","admission_general"),
("are tuition fees the same for rwandans and international","fees_same_international"),("i am feeling stressed","user_sad"),("lol you are funny","compliment")]
b=ChatBot(seed=1); ok=0
for q,e in T:
    _,m=b.respond(q,b.new_session()); g=m['intent']
    ok+=g==e
    if g!=e: print("✗",q,"expected",e,"got",g,m['confidence'])
print(f"FRESH UNSEEN SET: {ok}/{len(T)} = {ok/len(T):.1%}")
