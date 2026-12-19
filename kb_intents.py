"""Intents: training patterns + answers. All factual answers come from the two brochures.

answer can be:  str | list[str] (random pick) | dict keyed by institution
('ulk', 'upi', 'default').  `handler` names a dynamic handler in engine.py.
"""

ULK_PHONE_K = "0788304086 / 0788303670 / 0788304081 / 0788315737 / 0788302644 / 0788302348"
ULK_PHONE_G = "0788308792 / 0788303704 / 0788304173"
UPI_PHONE = "(+250) 788304086 / 788304083 / 788304172 / 788304615"

INTENTS = []


def I(tag, patterns, answer=None, handler=None):
    INTENTS.append(dict(tag=tag, patterns=patterns, answer=answer, handler=handler))


# =============================================================== SMALL TALK
I("greeting", [
    "good evening to you", "good day to you", "yo anybody home", "anybody there", "hello is anyone there",
    "hi", "hello", "hey", "hey there", "good morning", "good afternoon", "good evening", "greetings",
    "hello there", "hi there", "hiya", "yo", "howdy", "good day", "hello bot", "hi chatbot", "hola",
    "hello assistant", "hey bot", "heyyy", "helloo", "hii", "morning", "afternoon"],
  ["Hello! 👋 I'm the ULK & UPI assistant. Ask me about programmes, fees, admission, campuses or contacts.",
   "Hi there! 😊 How can I help you with Kigali Independent University (ULK) or ULK Polytechnic Institute (UPI) today?",
   "Hey! Welcome. What would you like to know about ULK or UPI?"])
I("greeting_kin", ["muraho", "muraho neza", "mwaramutse", "mwiriwe", "mwiriwe neza", "yego muraho", "mwaramutse neza",
                   "muraho cyane", "bite"],
  "Muraho! 👋 Nitwa ULK & UPI assistant. Mbwira icyo wifuza kumenya (I answer in English): programmes, fees, admission, contacts…")
I("greeting_fr", ["bonjour", "salut", "bonsoir", "coucou", "bonjour comment ca va", "salut tout le monde"],
  "Bonjour ! 👋 I'm the ULK & UPI assistant. I answer in English for now - ask me about programmes, fees, admission or contacts.")
I("kin_how_are_you", ["amakuru", "amakuru yawe", "amakuru se", "ni amakuru", "uraho"],
  "Ni meza, urakoze! 😊 How can I help you with ULK or UPI today?")
I("how_are_you", [
    "what's new with you", "whats new with you", "what are you up to", "what's up with you",
    "how are you", "how are you doing", "how's it going", "how do you do", "what's up", "whats up", "are you fine",
    "how is your day", "how have you been", "you good", "how r u", "how are u today", "hope you are well",
    "how are you today", "how is everything", "are you okay", "how is it going"],
  ["I'm doing great, thanks for asking! 😊 How can I help you today?",
   "All good on my side! Ask me anything about ULK or UPI."])
I("user_fine", [
    "i am fine", "i'm good", "i'm fine thanks", "doing well", "not bad", "i am great", "all good", "i am okay",
    "fine and you", "good and you", "great thanks", "i am doing well", "i'm doing great", "i am good thank you",
    "fine thank you", "i'm well", "pretty good"],
  "Glad to hear that! 😊 What would you like to know about ULK or UPI?")
I("user_sad", [
    "i am sad", "i feel tired", "i'm stressed", "i feel stressed about exams", "having a bad day",
    "i'm worried", "i am anxious", "i feel lonely", "i am not feeling well", "i'm feeling down", "i am overwhelmed",
    "i feel bad", "i am depressed", "life is hard"],
  "I'm sorry you're feeling that way. 💙 Take a breath - things can get better. If it's heavy, please talk to someone "
  "you trust or a counsellor. If I can make one thing easier, ask me about courses, fees or admission and I'll help.")
I("user_bored", [
    "i'm bored", "i am bored", "i am so bored", "i have nothing to do", "this is boring", "i feel bored",
    "i'm bored, entertain me", "nothing to do today", "i am bored at home", "so bored right now"],
  ["Bored? Let's fix that! 😄 Ask me for a joke, or explore something useful: the modules of your programme, the academic calendar or fees.",
   "Let's make it interesting 😄 Try “tell me a joke”, or ask me what you would study in your programme this year."])
I("chat_request", [
    "can we chat", "let's chat", "lets talk", "can we talk", "i want to chat", "talk to me", "let us have a conversation",
    "can i chat with you", "chat with me", "i just want to talk", "are you free to chat", "do you want to chat", "let's have a conversation",
    "can we have a chat", "wanna chat", "have a conversation with me"],
  ["Of course, I'm happy to chat! 😊 I'm best at everything about ULK and UPI - but ask away, and tell me what's on your mind.",
   "Sure! 😊 What would you like to talk about? I know a lot about ULK and UPI, and I can also share a joke."])
I("user_hobby", [
    "i love football", "i like football", "i play football", "i love music", "i like music", "i love basketball",
    "i like playing games", "my hobby is reading", "i love movies", "i enjoy dancing", "i love sports", "i like to read books",
    "i like coding", "i enjoy programming", "i love singing", "my favorite sport is volleyball", "i like watching movies", "i love travelling"],
  ["That sounds fun! 😊 I'm only a chatbot, so I can't join in, but I hope you enjoy it. For anything about your studies, I'm here.",
   "Nice! 🎉 A good hobby helps a lot during studies. Anything you'd like to know about ULK or UPI?"])
I("life_meaning", [
    "what is the meaning of life", "why are we here", "what is life", "why do we exist", "what is the purpose of life",
    "what is happiness", "what is love", "do you believe in god", "is there life after death", "what is the meaning of existence"],
  ["Big question! 🤔 I'm a chatbot, so I'll leave that one to philosophers - ULK's motto, “Science and Conscience”, is a good start though. What can I help you with about ULK or UPI?",
   "That's a deep one 😄 I can't answer it, but I can help you plan your studies - one of the good steps toward a meaningful life! 🎓"])
I("study_motivation", [
    "i am tired of studying", "i don't feel like studying", "i have no motivation", "motivate me", "i need motivation",
    "i want to give up on my studies", "studying is hard", "how can i stay motivated", "give me some motivation",
    "i'm exhausted from exams", "i can't focus on my studies", "i lost motivation", "encourage me", "i am tired of school"],
  ["You've got this! 💪 Take a short break, set one small goal for today, and reward yourself when it's done. Every module you finish is a step toward your degree. If it feels like too much, speak to a lecturer or counsellor.",
   "Studying can be tiring - that's normal. 🌱 Try short sessions (25 minutes, then a 5-minute break), sleep well, and review one topic at a time. You can do it!"])
I("bot_name", [
    "what is your name", "who are you", "what should i call you", "tell me your name", "are you a robot",
    "are you human", "are you a bot", "are you real", "are you an ai", "introduce yourself", "what are you",
    "your name", "do you have a name", "who am i talking to", "are you a person", "are you chatgpt"],
  "I'm the ULK & UPI Assistant 🤖 - a chatbot that uses NLP and a deep neural network trained on official "
  "ULK and UPI 2026-2027 information. I answer questions about programmes, fees, admission, campuses and contacts.")
I("creator", [
    "who created you", "who made you", "who built you", "who developed you", "who programmed you",
    "who is your creator", "where do you come from", "who built this chatbot", "who made this bot", "who is behind this chatbot", "who developed this assistant", "who trained you", "who wrote you", "who designed you", "how were you made", "how do you work",
    "what technology do you use", "are you machine learning", "what model are you"],
  "I was built as a university-assistant project: text is cleaned and understood with NLP (TF-IDF word and character "
  "features), a multi-layer neural network (deep learning) predicts what you're asking, and answers come from official "
  "ULK and UPI 2026-2027 information.")
I("capabilities", [
    "what can you do", "help", "help me", "how can you help me", "what do you know", "what can i ask you",
    "what topics do you cover", "what can i ask", "show me what you can do", "i need help", "menu", "options",
    "commands", "i have a question", "can i ask you something", "what information do you have",
    "what are you able to answer", "what do you cover", "i need some information"],
  "I can help with:\n• Programmes (bachelor's, master's, MBA, UPI advanced diplomas & B-Tech) and their duration\n"
  "• Tuition & registration fees, per campus and study mode (day / evening)\n• Admission requirements\n"
  "• Bank accounts for payment • Campuses, contacts, library, hostels\n• UPI's vision, mission, philosophy and values\n\n"
  "Try: \"How much is Law at Gisenyi evening?\" or \"What is the UPI mission?\"")
I("thanks", [
    "i am grateful for your help", "i'm grateful", "grateful for your help", "i really appreciate your help",
    "thanks", "thank you", "thank you so much", "thanks a lot", "many thanks", "appreciate it", "cheers", "thx",
    "ok thanks", "great thank you", "murakoze", "murakoze cyane", "merci", "merci beaucoup", "that was helpful",
    "you are helpful", "thank u", "tnx", "thanks for the help", "thank you very much"],
  ["You're welcome! 😊 Anything else I can help with?", "Happy to help! Let me know if you have more questions.",
   "Murakoze! Ask me anything else about ULK or UPI."])
I("goodbye", [
    "bye", "goodbye", "see you", "see you later", "talk to you later", "good night", "take care", "i am leaving",
    "that's all", "exit", "quit", "bye bye", "ciao", "gotta go", "murabeho", "au revoir", "bye for now",
    "till next time", "have a nice day", "no more questions", "see you soon", "see you tomorrow", "see you next week", "see you on monday", "see you around", "i have to go", "that is all for now", "alright goodbye then", "okay bye", "ok goodbye", "alright bye", "i am done thanks bye", "that will be all goodbye", "ok see you"],
  ["Goodbye! 👋 Welcome to ULK - and may God bless you.", "Bye! Come back any time. 😊", "Murabeho! Take care."])
I("compliment", [
    "you are smart", "great bot", "you are amazing", "nice job", "well done", "good bot", "you're awesome",
    "i like you", "you are very helpful", "impressive", "that's great", "awesome", "perfect", "excellent",
    "wonderful", "brilliant", "good answer", "great answer", "nice", "very good", "love it", "you are the best", "lol you are funny", "haha nice one", "you are so funny", "good one"],
  ["Thank you, that's kind! 😊 What else can I help with?", "Aww, thanks! Happy to help."])
I("insult", [
    "you are stupid", "you are useless", "this is bad", "you suck", "dumb bot", "you are wrong",
    "that is not correct", "you don't understand", "bad answer", "terrible bot", "i hate you", "you are not helpful",
    "that is not what i asked", "useless bot", "wrong answer", "you are dumb", "you didn't answer my question"],
  "Sorry about that - I'm still learning. 🙏 Could you rephrase your question? You can also contact ULK directly: "
  "info@ulk.ac.rw (Kigali) or info.gisenyi@ulk.ac.rw (Gisenyi).")
I("joke", [
    "tell me a joke", "make me laugh", "say something funny", "do you know any jokes", "joke", "got any jokes",
    "funny story", "entertain me", "tell me something funny", "another joke", "tell me another joke",
    "i want to laugh", "crack a joke"],
  ["Why did the student eat his homework? Because the teacher said it was a piece of cake! 😄",
   "Why was the math book sad? It had too many problems. 📘",
   "Why did the data scientist bring a ladder to class? To reach higher-dimensional learning! 😄",
   "What do you call a student who never stops asking questions? Future graduate of ULK! 🎓"])
I("affirm", [
    "yes", "yeah", "yep", "sure", "ok", "okay", "alright", "fine", "right", "correct", "absolutely", "of course",
    "yes please", "k", "okey", "yup", "uh huh", "sounds good", "go ahead", "please do", "oya", "yego"],
  "Great! What would you like to know?")
I("negate", [
    "no", "nope", "no thanks", "not really", "nothing", "no i'm good", "nah", "no thank you", "not now",
    "nothing else", "that's enough", "i am done", "no more", "oya sinshaka"],
  "No problem! If you think of anything else, just ask. 😊")
I("small_talk_personal", [
    "how old are you", "when were you born", "where do you live", "are you married", "do you have a family",
    "what is your favorite color", "do you sleep", "are you single", "do you eat", "what do you like",
    "do you have feelings", "do you have friends", "what is your hobby", "are you a boy or a girl", "can we be friends",
    "do you like music", "what is your favourite food", "do you get tired", "are you alive"],
  ["I'm a chatbot, so no birthday or family - but I do love answering questions about ULK and UPI! 😄",
   "Just a friendly bot living in a server. 🖥️ Ask me about programmes, fees or admission!"])

# =============================================================== OUT OF SCOPE / NOT IN BROCHURE
I("out_of_scope", [
    "who won the football match yesterday", "who won the football match", "football match results", "who won last night's game", "did arsenal win", "who is the best football player", "what time is the football game",
    "what is the weather today", "what is the weather in kigali", "weather in nairobi", "will it rain tomorrow", "who won the champions league", "who won the match yesterday", "latest football scores", "premier league results", "who is the president of rwanda", "capital of france", "how to cook rice",
    "write a python program", "what is 2+2", "who won the world cup", "bitcoin price", "tell me about harvard",
    "what is the time", "latest news", "play music", "translate this to spanish", "recommend a movie",
    "how to lose weight", "football scores", "stock market today", "asdfgh", "qwerty", "blah blah", "lorem ipsum",
    "tell me about makerere university", "fees at university of rwanda", "best university in africa",
    "who is elon musk", "solve this equation", "what is the population of kigali",
    "how do i make money online", "tell me a story", "what is artificial intelligence", "sing a song",
    "how far is the moon", "who invented the telephone", "give me a recipe", "tourist places in rwanda",
    "fees at the university of rwanda", "what is machine learning", "xyz abc", "jjjjj", "hmm", "?", "???",
    "what is the price of a phone", "flights to nairobi", "how tall is mount kilimanjaro", "tell me about mit",
    "where can i buy a laptop", "what is the best programming language", "who is the richest man"],
  "That's outside what I know 🤔. I only cover Kigali Independent University (ULK) and ULK Polytechnic Institute (UPI) "
  "- programmes, fees, admission, campuses and contacts. Try asking about one of those!")
I("not_in_brochure", [
    "when is the application deadline",
    "do you offer scholarships", "financial aid", "can i pay in installments",
    "hostel price", "how much is accommodation", "university ranking",
    "who are the lecturers", "class timetable", "link to apply online", "transfer credits",
    "exemptions", "dress code", "is there a uniform", "fee increase", "internship opportunities",
    "job placement after graduation", "student clubs", "sports at ulk", "canteen", "wifi on campus",
    "directions to the campus", "how to get to ulk by bus",
    "tuition payment deadline", "late registration", 
    "what is the grading system", "pass mark", "how many credits", "course units", "do you have a sports field",
    "parking", "student id card replacement", "how many students are enrolled now", "is there a discount",
    "scholarship for orphans", "can i defer admission", "how do i reach the campus by taxi", "how do i get to the campus", "nearest bus stop", "transport to campus", "how far is the campus from town", "change of programme", "deadline to pay fees", "does ulk have a gym", "is there a swimming pool", "is there a cafeteria", "is there a clinic on campus", "security at the campus", "is there a bus for students", "does ulk have a football pitch", "can i work while studying", "do you have a chapel", "does ulk have a bookshop", "what are the opening hours", "office hours", "how do i get my transcript", "do you have a sports team", "how many lecturers are there", "student to teacher ratio", "tuition in dollars", "can i pay with mobile money", "mobile money payment", "can i pay by card", "are there part time jobs for students"],
  "I don't have that information 📄, so I don't want to guess. Please ask ULK directly:\n"
  "• Kigali: info@ulk.ac.rw - " + ULK_PHONE_K.split(" / ")[0] + "\n• Gisenyi: info.gisenyi@ulk.ac.rw - " +
  ULK_PHONE_G.split(" / ")[0] + "\n• UPI: polytechnic.institute@ulk.ac.rw - +250 788304086\nWebsite: www.ulk.ac.rw")

# =============================================================== ULK / UPI GENERAL
I("about", [
    "what is ulk", "tell me about ulk", "tell me about the university", "what is kigali independent university",
    "give me an overview", "describe the university", "about ulk", "introduce ulk", "what is this university about",
    "who is ulk", "tell me about upi", "what is upi", "what is ulk polytechnic institute", "tell me about the polytechnic",
    "about upi", "describe ulk polytechnic institute", "what is the polytechnic institute", "overview of the institute",
    "i want to know about the university", "give me general information", "general information", "general info about ulk",
    "what kind of institution is ulk", "is ulk private or public", "is ulk a private university", "kigali independent university ulk", "is ulk government owned", "is ulk owned by the government", "who owns ulk", "is ulk a public university"],
  {"ulk": "🎓 **Kigali Independent University ULK** is an accredited, leading private university founded in 1996. "
          "So far 42,958 students from over 25 nationalities have graduated from ULK, and it keeps receiving national and "
          "international candidates.\n• Motto: *Science & Conscience*\n• Two campuses: Kigali and Gisenyi\n"
          "• Five schools awarding Bachelor's degrees (Education; Economics & Business Studies; Law; Social Sciences; "
          "Science & Technology) plus 16 Master's/MBA programmes.",
   "upi": "🛠️ **ULK Polytechnic Institute (UPI)** is a private technical higher learning institution founded on 2 October 2014. "
          "It trains competent, hands-on technicians with moral and civic values, and has graduated 2,346 students from more "
          "than 25 countries.\n• Motto: *Science, Conscience and Skills*\n• Offers Advanced Diploma (A1) and Bachelor of Technology "
          "(B-Tech, A0) in Civil Engineering and Electrical & Electronics Engineering, plus a short course for linesmen.",
   "default": "🎓 **Kigali Independent University ULK** is an accredited, leading private university founded in 1996, with "
              "42,958 graduates from over 25 nationalities, campuses in Kigali and Gisenyi, five schools awarding Bachelor's degrees "
              "and 16 Master's/MBA programmes.\n🛠️ **ULK Polytechnic Institute (UPI)** is its technical institute (founded 2014) "
              "offering Advanced Diplomas and B-Tech in engineering.\nAsk me about either one!"})
I("founded", [
    "when was ulk founded", "when was the university created", "year of creation", "when was ulk established",
    "how old is ulk", "history of ulk", "when was upi founded", "when was the polytechnic created",
    "creation and agreement", "under which law is upi governed", "legal status of the polytechnic",
    "is ulk accredited", "is upi accredited", "is the university recognized", "which ministerial order governs upi",
    "founding date", "when did ulk start", "since when does ulk exist", "who founded ulk", "when was the institute established",
    "legal framework", "is ulk recognised by the government", "is the institute registered"],
  {"ulk": "ULK was founded in **1996** and is an **accredited** and leading private university.",
   "upi": "UPI is a private technical higher learning institution **founded on 2 October 2014**. It is governed by law "
          "no 010/2021 of 16/2/2021 determining the organization of education, Ministerial order no 001/MINEDUC/2021 of "
          "20/10/2021 determining standards in education, and Ministerial order no 003/MINEDUC/2021 of 20/10/2021 determining "
          "the Rwanda Qualification Framework.",
   "default": "• **ULK** - founded in **1996**; an accredited, leading private university.\n• **UPI** - founded on **2 October 2014**; "
              "governed by law no 010/2021 of 16/2/2021 and Ministerial orders no 001/MINEDUC/2021 and 003/MINEDUC/2021 of 20/10/2021 "
              "(organization of education, education standards and the Rwanda Qualification Framework)."})
I("graduates", [
    "how many students have graduated", "number of graduates", "how many alumni", "how many students graduated from ulk",
    "how many nationalities", "how many countries do students come from", "do you have international students",
    "number of graduates from upi", "how many students graduated from the polytechnic", "graduation statistics",
    "how many students studied at ulk", "how many people have finished ulk", "are there foreign students",
    "students from other countries", "how many graduates so far", "total graduates"],
  {"ulk": "So far **42,958 students** from over **25 nationalities** have graduated from ULK, and it continues to receive candidates "
          "at national and international levels.",
   "upi": "Since its creation in 2014, UPI has graduated **2,346 students** from more than **25 different countries**, and it continues "
          "to receive national and international candidates.",
   "default": "• ULK: **42,958 graduates** from over 25 nationalities\n• UPI: **2,346 graduates** (since 2014) from more than 25 countries"})
I("motto", [
    "what is the motto", "what is ulk motto", "what is the slogan", "university motto", "upi motto", "what is the motto of upi",
    "tell me the motto", "science and conscience", "science conscience and skills", "what does the logo say",
    "what is the tagline", "institution motto", "what is your slogan", "motto of the polytechnic"],
  {"ulk": "ULK's motto is **“Science & Conscience”**.", "upi": "UPI's motto is **“Science, Conscience and Skills”**.",
   "default": "• ULK: **“Science & Conscience”**\n• UPI: **“Science, Conscience and Skills”**"})
I("values", [
    "what are ulk values", "what are the values", "core values", "values and principles", "what are your principles",
    "upi values and principles", "what does the university stand for", "integrity humility determination excellence",
    "tell me about your values", "what values does the polytechnic have", "principles of the institute", "what do you value"],
  "Both ULK and UPI are built on four values: **Integrity, Humility, Determination and Excellence**.")
I("vision", [
    "what is the vision", "upi vision", "vision of the polytechnic", "what is your vision", "vision statement",
    "what does upi want to become", "tell me the vision", "ulk vision", "vision of ulk polytechnic institute",
    "what is the vision of the institute", "long term goal", "what does the institute aim for"],
  {"ulk": "I don't have a ULK vision statement. UPI's vision is: *In line with the vision of the Government of Rwanda to promote practical "
          "skills, ULK Polytechnic Institute aims to stand out as a remarkable Institute for excellence with hands-on skills and highly "
          "motivated students endowed with elevated ethical values.*",
   "default": "**UPI Vision:** In line with the vision of the Government of Rwanda to promote practical skills, ULK Polytechnic Institute "
              "aims to stand out as a remarkable Institute for excellence with hands-on skills and highly motivated students endowed with "
              "elevated ethical values."})
I("mission", [
    "what is the mission", "upi mission", "mission of the polytechnic", "what is your mission", "mission statement",
    "ulk mission", "what is the mission of ulk polytechnic institute", "what is the purpose of the institute",
    "why does upi exist", "tell me the mission", "mission of the institute", "what does the institute do"],
  {"ulk": "I don't have a ULK mission statement. UPI's mission is: *to educate, teach, conduct technical projects and serve the community - "
          "providing students with competitive, creative, innovative skills that help find solutions on the labour market.*",
   "default": "**UPI Mission:** to educate, teach, conduct technical projects and serve the community. The fundamental mission is to provide "
              "students with competitive, creative, innovative skills which will contribute to finding solutions on the labour market."})
I("objectives", [
    "what are the objectives", "upi objectives", "objectives of the polytechnic", "what are the goals", "list the objectives",
    "what does upi aim to achieve", "aims of the institute", "objectives related to the mission", "what are your aims",
    "goals of ulk polytechnic institute", "institute objectives"],
  "**UPI objectives:**\n• Contribute to hands-on, skills-based capacity building\n• Promote project innovation that serves the community\n"
  "• Provide middle technicians with technical training to meet community needs\n• Provide service to the community\n"
  "• Train competent technicians with moral and civic values\n• Train technicians to become creative and self-employed")
I("philosophy", [
    "what is the philosophy", "upi philosophy", "philosophy of the polytechnic", "what does upi believe",
    "tell me the philosophy", "what is your philosophy", "faith in god", "what is the belief of the institute",
    "philosophy of ulk polytechnic institute", "religion at upi", "is the university religious", "what are your beliefs"],
  "**UPI philosophy:**\n1. To have faith in God\n2. To know your mission on earth\n3. To live ethical values\n4. To have positive thoughts")

# --- campuses / contacts
I("campuses", [
    "where can i find ulk", "where can i find the university", "where can i find ulk campus", "where do i find ulk",
    "where is ulk located", "how many campuses does ulk have", "what campuses do you have", "where are your campuses",
    "campus locations", "where is the university", "is there a campus in gisenyi", "do you have a campus in kigali",
    "ulk campuses", "where can i study ulk", "location of ulk", "which cities is ulk in", "where is upi located",
    "where is the polytechnic", "address of the university", "p.o box of ulk", "postal address", "where are you based",
    "does ulk have branches", "ulk has how many campuses"],
  {"upi": "UPI has no campus location listed. Contact: polytechnic.institute@ulk.ac.rw, " + UPI_PHONE +
          ", www.ulkpolytechnic.ac.rw.",
   "default": "ULK has **two campuses**:\n• **Kigali Campus** - P.O. Box 2280 Kigali\n• **Gisenyi Campus** - P.O. Box 243 Gisenyi\n"
              "Ask me for contacts, programmes or fees per campus!"})
I("contact", [
    "who can i talk to about my fees", "who can i talk to", "who should i speak to about admission", "who can i speak to about my tuition", "who do i talk to about registration", "who can i ask about my fees",
    "how can i contact ulk", "ulk phone number", "what is the email of ulk", "contact details", "website of ulk",
    "give me the phone number", "how do i reach the university", "contact kigali campus", "contact gisenyi campus",
    "email address of the university", "what is the website", "contact upi", "upi phone number", "email of the polytechnic",
    "website of ulk polytechnic institute", "how to call the university", "customer service number", "who do i call",
    "i want to speak to someone", "ulk email", "ulk telephone", "phone numbers", "contact information", "admissions office contact",
    "where can i get more information", "how to reach upi", "polytechnic contacts"],
  handler="contact")
I("schools", [
    "what schools does ulk have", "list the schools", "how many schools are there", "which faculties does ulk have",
    "faculties at ulk", "what are the five schools", "schools awarding bachelor degrees", "what departments does ulk have",
    "show me the faculties", "which schools exist", "ulk schools", "what faculties are available", "name the schools",
    "how many faculties", "list of departments"],
  "ULK runs **five schools** awarding Bachelor's degrees:\n"
  "A. **School of Education** (Sciences in Education; Languages & Humanities in Education)\n"
  "B. **School of Economics and Business Studies** (Economics, Accounting, Finance)\n"
  "C. **School of Law**\n"
  "D. **School of Social Sciences** (International Relations, Development Studies)\n"
  "E. **School of Science and Technology** (Dept. of Computer Science: Networking, Software Engineering, Data Science)\n"
  "It also offers 16 Master's/MBA programmes. UPI (ULK Polytechnic Institute) is separate and runs Civil Engineering and "
  "Electrical & Electronics Engineering departments.")
I("school_education", [
    "tell me about the school of education", "what programmes are in the school of education", "education programmes",
    "teaching courses", "what education courses do you have", "bachelor of education options", "school of education fees",
    "sciences in education", "languages and humanities in education", "can i study to become a teacher", "teacher training programmes",
    "what are the areas of specialization in education", "department of sciences in education", "education department",
    "i want to become a teacher", "which education combinations are available"],
  "**School of Education** (4 years day / 5 years holidays):\n"
  "*Dept. of Sciences in Education (3 areas)*\n• Biology & Chemistry (Kigali Campus only) - 540,000 Rwf/year\n"
  "• Mathematics & Physics - 540,000 Kigali / 450,000 Gisenyi\n• Computer Science & Physics - 540,000 Kigali / 450,000 Gisenyi\n"
  "*Dept. of Languages & Humanities in Education (4 areas)* - 450,000 Kigali / 420,000 Gisenyi per year\n"
  "• Geography & History • English & French • English & Kinyarwanda • English & Kiswahili")
I("school_economics", [
    "tell me about the school of economics and business studies", "what programmes are in the school of business",
    "business studies programmes", "school of economics", "economics and business school", "what business courses do you have",
    "bachelor programmes in economics accounting finance", "school of business fees", "i like business what can i study",
    "business bachelor options", "economics school", "school of economics and business studies"],
  "**School of Economics and Business Studies** (3 years): Bachelor of **Economics**, **Accounting** and **Finance**.\n"
  "Tuition per year: Kigali - 660,000 (day) / 720,000 (evening & weekend); Gisenyi - 510,000 (day) / 570,000 (evening & weekend).")
I("school_law", [
    "tell me about the school of law", "law school", "what do you offer in law", "do you have a law faculty",
    "school of law programmes", "can i study law at ulk", "law programmes", "i want to be a lawyer", "law faculty",
    "what law courses exist", "is there a law degree", "what is taught in the school of law", "what do students learn in law school", "what is studied in the school of law", "school of law courses", "what does the school of law teach"],
  "**School of Law** offers the **Bachelor of Law** (3 years). Tuition per year: 660,000 Rwf (day) / 720,000 Rwf (evening & weekend) at both "
  "Kigali and Gisenyi. Law-related Master's: Master of Law in Public International Law and Master of International Economics & Business Law.")
I("school_social", [
    "tell me about the school of social sciences", "social sciences programmes", "what is in the social sciences school",
    "social science courses", "what do you offer in social sciences", "school of social sciences fees",
    "social sciences faculty", "i like politics what can i study", "diplomacy programmes"],
  "**School of Social Sciences** (3 years): **International Relations** and **Development Studies**. Tuition per year: Kigali - 660,000 (day) / "
  "720,000 (evening & weekend); Gisenyi - 510,000 (day) / 570,000 (evening & weekend).")
I("school_science_tech", [
    "tell me about the school of science and technology", "computer science programmes", "it programmes", "technology courses at ulk",
    "what computing programmes do you have", "school of science and technology fees", "department of computer science",
    "computer science majors", "what can i major in computer science", "ict courses", "what tech courses are available",
    "i love computers what can i study", "i want to study computing", "bachelor of computer science options", "what can i study in computer science", "what can i study in the school of science and technology", "what is offered in computer science", "computing programmes", "what is taught in computer science", "ict programmes at ulk"],
  "**School of Science and Technology - Dept. of Computer Science**: Bachelor of Computer Science (4 years) with a major in **Networking**, "
  "**Software Engineering** or **Data Science**.\nTuition per year: Kigali - 750,000 (day) / 810,000 (evening); Gisenyi - 540,000 (day) / 600,000 (evening).")
I("bachelor_list", [
    "what bachelor programmes do you offer", "list all bachelor degrees", "undergraduate programmes", "what can i study at ulk",
    "list of courses", "all programmes", "what courses do you offer", "which degrees are available", "what are the bachelors",
    "undergraduate courses available", "show me all the programmes", "what degrees can i get", "available courses",
    "what programs are offered at ulk", "bachelor degree list", "courses at ulk", "what do you teach", "what can i study",
    "programmes offered"],
  "**ULK Bachelor's programmes (Kigali & Gisenyi):**\n"
  "• *Education:* Biology & Chemistry (Kigali only); Mathematics & Physics; Computer Science & Physics; Geography & History; English & French; "
  "English & Kinyarwanda; English & Kiswahili\n• *Economics & Business:* Economics; Accounting; Finance\n• *Law:* Law\n"
  "• *Social Sciences:* International Relations; Development Studies\n• *Computer Science:* Networking; Software Engineering; Data Science\n\n"
  "Also available: Master's/MBA programmes (ask \"list masters\") and UPI's Advanced Diploma & B-Tech (ask \"UPI programmes\").")
I("masters_list", [
    "what masters programmes do you offer", "list masters programmes", "postgraduate programmes", "mba programmes",
    "master degrees available", "what masters can i study", "list all masters", "do you offer mba", "which mba specializations",
    "masters courses", "graduate programmes", "postgraduate courses available", "i want to do a masters", "available mba courses",
    "how many masters programmes", "what mbas do you have", "masters programs list", "msc programmes", "show me master programmes"],
  "**ULK Master's programmes (2 years, 160,000 Rwf per module):**\n"
  "*10 modules:* Master of Business Administration; Finance; Accounting; Science in Economics (MSc); Governance; Development Studies; "
  "Law in Public International Law; International Economics & Business Law; Science in Internet Systems (MSc)\n"
  "*16 modules (MBA):* Finance; Marketing; Accounting; Project Management; Human Resource Management; Procurement & Supply Chain Management\n"
  "*14 modules:* Master of Science in Software Engineering (MSc)\nSupervision (thesis), degree & gown fees: 360,000 Rwf.")
I("study_modes", [
    "do you have evening classes", "weekend classes", "holiday programme", "what are the study modes", "day or evening programme",
    "can i study while working", "part time study", "do you offer evening programmes", "weekend programme available",
    "are there holiday classes", "evening and weekend programmes", "what are the class schedules", "study options for workers",
    "can i study in the evening", "what is the holidays programme", "how are classes organised"],
  "ULK offers several study modes:\n• **Day** and **Evening & Weekend** programmes (Economics, Finance, Accounting, International Relations, "
  "Development Studies, Law; Computer Science has day and evening)\n• **Education**: 4 years (day) or 5 years (holidays)\n"
  "UPI offers **Day** and **Evening** programmes for the Advanced Diploma; the B-Tech is a 1-year programme.\nI don't have the exact class times.")
I("durations_general", [
    "how long are the bachelor programmes", "how many years is a degree", "duration of programmes", "how long does it take to graduate",
    "how many years do i study", "length of studies", "how long is the masters", "how many years is the masters programme",
    "duration of study at ulk", "how many years for education programmes", "how long will i study", "years of study for each degree"],
  "**Durations at ULK:** Education 4 years (day) / 5 years (holidays); Economics, Accounting, Finance, International Relations, Development Studies "
  "and Law 3 years; Computer Science (Networking, Software Engineering, Data Science) 4 years; Master's/MBA 2 years.\n"
  "**UPI:** Advanced Diploma 3 years; B-Tech 1 year.")
I("campus_programmes", [
    "what programmes are available at gisenyi", "which courses are offered in kigali campus", "what can i study at gisenyi campus",
    "programmes at the kigali campus", "is law available at gisenyi", "courses at gisenyi", "what is offered in gisenyi",
    "gisenyi campus programmes", "kigali campus programmes", "which programmes are only in kigali", "what do you teach in gisenyi",
    "list courses for gisenyi", "available programmes per campus", "which campus offers what"],
  handler="campus_programmes")

# =============================================================== ADMISSION
I("admission_ug", [
    "admission requirements for undergraduate", "what do i need to join a bachelor programme", "requirements to study at ulk",
    "documents needed for undergraduate admission", "what documents do i need to register", "entry requirements for bachelor",
    "what do i need to enroll in a bachelor", "requirements for bachelor's degree", "undergraduate admission", "how to join ulk as an undergraduate",
    "what should i bring to register", "required documents for first year", "bachelor admission documents", "i finished high school what do i need",
    "documents for new students", "undergraduate requirements", "what certificate do i need to join"],
  {"upi": "UPI: registration fees 45,000 Rwf; tuition is the same for national and international students; "
          "medical insurance 80,000 Rwf (required for international students). It does not list a document checklist - please contact "
          "polytechnic.institute@ulk.ac.rw or " + UPI_PHONE.split(" / ")[0] + ".",
   "default": "**Undergraduate admission requirements (ULK):**\n1. Notarised copy of high school certificate\n"
              "2. Equivalence if you have a foreign certificate (apply via www.irembo.gov.rw)\n"
              "3. Payment of medical insurance: 80,000 Rwf (required for international students)\n4. Copy of ID/passport\n"
              "Registration fee: 45,000 Rwf (student card included)."})
I("admission_masters", [
    "admission requirements for masters", "what do i need to join a masters programme", "requirements for postgraduate",
    "documents needed for masters", "masters entry requirements", "how to enroll in masters", "requirements for mba",
    "what documents for masters admission", "i have a bachelor degree what do i need for masters", "postgraduate admission",
    "masters application documents", "what to bring for masters", "master's requirements", "admission to mba",
    "how can i get admitted for a masters", "do i need a transcript for masters"],
  "**Master's admission requirements (ULK):**\n1. Certified copies of high school national certificate, degree and undergraduate transcripts\n"
  "2. Equivalence if you have a foreign degree (apply via www.irembo.gov.rw)\n3. To know the requirements, visit www.hec.gov.rw\n"
  "4. Copy of ID/passport\n5. Tuition: payment is done per module (160,000 Rwf)\n6. Renewal of registration (after 1 year): 45,000 Rwf\n"
  "7. Medical insurance: 80,000 Rwf (required for international students)")
I("admission_general", [
    "admission requirements", "how do i join ulk", "how to apply", "how can i be admitted", "i want to apply", "how to enroll",
    "how do i register", "requirements to study", "what are the requirements", "i want to study at ulk", "application process",
    "how do i apply to the university", "how to become a student", "how to join the polytechnic", "how can i enrol",
    "what is needed for admission", "can i apply", "admission", "registration process", "i would like to join your university"],
  {"upi": "**UPI admission info:** registration fees 45,000 Rwf; administrative and tuition fees are the same for national and international "
          "students; medical insurance 80,000 Rwf for international students. I don't have the detailed application steps or documents - contact "
          "polytechnic.institute@ulk.ac.rw / " + UPI_PHONE.split(" / ")[0] + ".",
   "default": "**To join ULK you need:**\n*Undergraduate:* notarised copy of high school certificate; equivalence for foreign certificates (www.irembo.gov.rw); "
              "copy of ID/passport; medical insurance 80,000 Rwf for international students.\n*Master's:* certified copies of high school certificate, degree "
              "and undergraduate transcripts; equivalence if foreign degree; ID/passport; 160,000 Rwf per module.\nRegistration: 45,000 Rwf. I don't "
              "have the application steps - ask info@ulk.ac.rw. Say \"undergraduate\" or \"masters\" for the full list."})
I("equivalence", [
    "what is equivalence", "i have a foreign certificate", "how do i get equivalence", "foreign degree recognition", "irembo equivalence",
    "can i join with a foreign diploma", "equivalence of certificate from another country", "my certificate is from kenya", "where to apply for equivalence",
    "hec requirements", "what is hec", "i studied abroad can i apply", "international certificate admission", "uganda certificate equivalence"],
  "If your certificate or degree is **foreign**, you need an **equivalence**, which you can obtain by applying through **www.irembo.gov.rw**. "
  "For Master's requirements you can also check **www.hec.gov.rw**.")
I("medical_insurance", [
    "medical insurance", "how much is medical insurance", "is medical insurance required", "health insurance for students",
    "international students medical insurance", "do i have to pay for insurance", "what is the insurance fee", "insurance cost 80,000",
    "who pays medical insurance", "is there health cover", "do local students pay medical insurance"],
  "**Medical insurance: 80,000 Rwf**, required for **international students** (both ULK and UPI).")
I("registration_fee", [
    "how much is the registration fee", "registration fees", "what is the registration fee", "how much to register",
    "cost of registration", "student card fee", "does registration include student card", "how much is renewal of registration",
    "renewal of registration", "registration renewal fee", "registration cost for new students", "how much do i pay to register",
    "is the registration fee included in tuition", "application fee", "registration price", "how much is the student card", "price of the student id card", "what does the student card cost", "student card price"],
  "**Registration fee: 45,000 Rwf** (student card included) at ULK and UPI. For Master's students, **renewal of registration** (after 1 year) is "
  "**45,000 Rwf**.")
I("fees_overview", [
    "how much are the fees", "what are the tuition fees", "tuition fees", "how much is tuition", "school fees", "how much do i pay",
    "what is the cost of studying at ulk", "fees", "price of programmes", "cost of study", "how expensive is ulk", "fee structure",
    "what is the fee", "how much does it cost to study", "tuition per year", "annual fees", "tell me about fees", "tuition and registration fees",
    "fees per school", "is ulk expensive", "how much for a degree", "what do students pay"],
  "**Fees overview (per year unless stated):**\n• Registration: 45,000 Rwf (all)\n• Education: 420,000-540,000 Rwf depending on programme & campus\n"
  "• Economics, Finance, Accounting, Int. Relations, Development Studies: 510,000-720,000 Rwf; Law: 660,000-720,000 Rwf\n"
  "• Computer Science: 540,000-810,000 Rwf\n• Master's/MBA: 160,000 Rwf per module (10, 14 or 16 modules over 2 years)\n"
  "• UPI Advanced Diploma: 690,000 (day) / 750,000 (evening); UPI B-Tech: 1,200,000 Rwf for the 1-year programme\n"
  "• Medical insurance (international students): 80,000 Rwf\nTell me a programme (and campus/day/evening) for exact figures, e.g. \"fees for Data Science at Gisenyi\".")
I("fees_same_international", [
    "do international students pay more", "are fees the same for foreigners", "tuition for international students", "difference between local and foreign fees",
    "do foreigners pay the same", "fees for non rwandans", "is tuition different for international students", "national vs international fees",
    "are fees the same for rwandans and foreigners", "extra charges for international students"],
  "Administrative and tuition fees are the **same for national and international students**. International students additionally pay "
  "**medical insurance of 80,000 Rwf**.")
I("refund", [
    "are fees refundable", "refund policy", "can i get my money back", "will i get a refund", "is registration refundable",
    "refund of tuition", "can i cancel and get a refund", "what if i pay twice", "double payment", "money back guarantee",
    "i paid by mistake", "are academic fees refundable", "can i get reimbursed"],
  "Registration and academic fees are **not refundable, except in case of double payment**.")
I("thesis_fees", [
    "how much is the thesis fee", "supervision fees", "degree and gown fees", "graduation fees", "how much is the gown", "thesis supervision cost",
    "what are the supervision fees", "cost of graduation", "do i pay for the thesis", "project supervision fee", "graduation gown cost",
    "final year fees", "degree fee", "what do i pay at the end of studies", "thesis degree and gown"],
  "**Supervision (thesis/project), degree & gown fees:**\n• ULK Education & Economics/Business section: 250,000 Rwf; ULK Social Sciences/Law/Science & Technology section: 230,000 Rwf "
  "(please confirm the amount for your programme with admissions)\n• ULK Master's: 360,000 Rwf\n• UPI Advanced Diploma: 250,000 Rwf\n"
  "• UPI B-Tech: 360,000 Rwf")
I("bank", [
    "bank accounts", "where do i pay tuition", "how do i pay fees", "account number for payment", "which banks can i use",
    "bank details", "how to pay school fees", "ulk bank account", "i want to pay my fees", "payment methods", "pay at bank of kigali",
    "equity bank account", "i&m bank account", "unguka bank account", "account number kigali campus", "account number gisenyi campus",
    "where should i deposit the money", "upi bank account", "payment details", "bk account", "how can i pay"],
  handler="bank")

# =============================================================== FACILITIES
I("library", [
    "does ulk have a library", "how many books are in the library", "tell me about the library", "library facilities",
    "physical library", "digital library", "how many computers in the library", "e-library", "library resources", "can i borrow books",
    "do you have a digital library", "computers for students", "how big is the library", "library size", "are there computer labs", "is there a place to read books on campus", "where can i read books", "do you have books for students", "reading room", "can students use computers"],
  "📚 ULK has a **physical library with more than 125,591 title books** and **digital libraries with more than 400 computers**.")
I("hostels", [
    "is there accommodation in kigali for foreign students", "accommodation for foreign students in kigali", "where will i sleep as a student", "where do foreign students stay", "housing in kigali for students", "accommodation in gisenyi campus", "how much are the hostels in gisenyi", "does the hostel include meals and wifi",
    "do you provide student housing", "do you offer student housing", "is housing provided for students", "housing for students",
    "does ulk have hostels", "student accommodation", "where can i stay", "student hostels", "do you have dormitories",
    "is there housing for students", "accommodation at ulk", "residence for students", "boarding", "where do students live",
    "can i live on campus", "hostel availability", "tell me about hostels", "dorm"],
  "🏠 **Accommodation (from the ULK website):**\n• **Gisenyi Campus:** hostels are available to local and international students. The monthly fee covers water, electricity, "
  "wireless internet and meals (the amount isn't published online).\n• **Kigali Campus:** no hostels yet - a university team helps international students find "
  "affordable housing nearby and connects them with landlords.\nFor prices and booking, contact the campus (Kigali: info@ulk.ac.rw; Gisenyi: info.gisenyi@ulk.ac.rw).")
I("facilities", [
    "what facilities does ulk have", "campus facilities", "tell me about the campus", "what is on campus", "student facilities",
    "what services do you provide", "facilities at the polytechnic", "labs at upi", "does upi have laboratories", "practical workshops",
    "do you have workshops", "equipment for training", "what do students have access to", "campus life"],
  "🏫 ULK has a **physical library (125,591+ title books)**, **digital libraries with 400+ computers**, **student hostels**, "
  "two campuses (Kigali, Gisenyi). UPI stresses hands-on skills, with practical labs and field training "
  "(electronics equipment, surveying, construction, linesman training).")
I("language", [
    "what language is used for teaching", "do you teach in english", "what language are courses taught in", "are the courses in english", "is everything taught in english", "which language do lecturers use", "are classes in english or french", "do you teach in french", "do you teach in kinyarwanda", "what is the medium of instruction", "language of instruction", "is teaching in french",
    "which languages are used", "do you speak french", "do you speak kinyarwanda", "can you speak kinyarwanda",
    "what languages do you speak", "can we talk in french", "parlez vous francais", "speak kinyarwanda"],
  "**All courses are taught in English**, except language courses such as French or Kinyarwanda, which are taught in those languages. "
  "ULK also offers education combinations such as English & French, English & Kinyarwanda and English & Kiswahili.\n\n"
  "The chatbot itself understands and answers in **English, Français, Kinyarwanda, Kiswahili and العربية** - just write in your language and I reply in it (or say \"speak French\").")

# =============================================================== UPI
I("upi_vs_ulk", [
    "what is the difference between ulk and upi", "is upi part of ulk", "ulk vs upi", "difference between the university and the polytechnic",
    "what is upi compared to ulk", "how is upi related to ulk", "are ulk and upi the same", "ulk or upi which one", "polytechnic or university",
    "which one should i choose ulk or upi", "relationship between ulk and upi"],
  "• **ULK (Kigali Independent University)** - university: Bachelor's (Education, Economics & Business, Law, Social Sciences, Computer Science) and Master's/MBA, "
  "campuses in Kigali & Gisenyi.\n• **UPI (ULK Polytechnic Institute)** - technical higher-learning institution: Advanced Diploma (A1, 3 years) and B-Tech (A0, 1 year) in "
  "Civil Engineering and Electrical & Electronics Engineering.\nUPI uses the same four bank accounts as ULK Kigali, one shared phone number and the ulk.ac.rw e-mail domain. "
  "Choose based on whether you want a university degree or hands-on technical training.")
I("upi_departments", [
    "what departments does upi have", "upi departments", "list the departments of the polytechnic", "what are the departments at ulk polytechnic institute",
    "departments at the institute", "what engineering departments are there", "which engineering courses do you offer", "what is civil engineering department",
    "tell me about electrical and electronics engineering", "what does the eee department offer", "civil engineering options", "what technical courses are available",
    "engineering programmes", "what can i study at upi", "tell me about the departments", "department of civil engineering", "eee department", "ce department"],
  "UPI has **two departments**:\n**A. Civil Engineering (CE)** - Construction Technology; Land Survey Engineering.\n"
  "**B. Electrical and Electronics Engineering (EEE)** - Electrical Technology; Electronics and Telecommunication Technology.\n"
  "Each is offered as an **Advanced Diploma (A1, 3 years)** and a **B-Tech (A0, 1 year)**. UPI also runs a short course: Training of Linesmen.")
I("upi_programmes", [
    "what programmes does upi offer", "upi programmes", "polytechnic courses", "advanced diploma programmes", "what is the advanced diploma",
    "what is b-tech", "bachelor of technology programmes", "what is a0 and a1", "difference between advanced diploma and b-tech",
    "what levels does upi offer", "upi levels", "do you offer diplomas", "technical programmes available", "what is btech",
    "list upi courses", "how long is the advanced diploma", "how long is b tech", "what is the a1 level", "what is the a0 level"],
  '**UPI programmes (ULK Polytechnic Institute):**\n• *Civil Engineering:* Construction Technology; Land Survey Engineering\n• *Electrical & Electronics Engineering:* Electrical Technology; Electronics & Telecommunication Technology\n• *Levels:* **Advanced Diploma (A1)** - 3 years; **Bachelor of Technology / B-Tech (A0)** - 1 year. Each field is offered at both levels.\n• *Fees:* Advanced Diploma 690,000 Rwf/year (day) or 750,000 Rwf/year (evening); B-Tech 1,200,000 Rwf. Supervision (project), degree & gown: 250,000 Rwf (Advanced Diploma) / 360,000 Rwf (B-Tech).\nAlso available: ULK Bachelor\'s (ask "list bachelors") and Master\'s/MBA (ask "list masters").')
I("upi_short_course", [
    "do you have short courses", "training of linesman", "linesman course", "short course at upi", "what is the linesman training",
    "lineman training", "do you offer short training", "electrician training", "power line training", "short courses available",
    "how long is the linesman course", "how much is the linesman course", "short term courses", "lines man short course"],
  "UPI offers a **short course: Training of Linesmen** (practical training on electric poles/lines). I don't have its "
  "duration, fees or dates - contact polytechnic.institute@ulk.ac.rw or " + UPI_PHONE.split(" / ")[0] + ".")

# =============================================================== PROGRAMME-SPECIFIC (dynamic)
I("prog_fees", [
    "how much is tuition for law", "what is the fee for data science", "how much does computer science cost", "fees for accounting at gisenyi",
    "price of economics evening", "tuition for networking in kigali", "how much is software engineering day", "cost of the master of finance",
    "how much is the mba in marketing", "fees for civil engineering at upi", "how much is the advanced diploma in electrical technology",
    "how much is b-tech in land survey", "how much do i pay for international relations", "what is the tuition of development studies",
    "how much is bachelor of education in english and french", "fees for mathematics and physics at gisenyi", "cost of finance evening and weekend",
    "how much does it cost to study law in kigali", "tuition of the msc in software engineering", "fee for construction technology evening",
    "what are the fees of biology and chemistry", "price for accounting day kigali", "how much is data science at gisenyi campus",
    "how much does the master of governance cost", "mba project management cost", "tuition fee per module for masters", "cost of electronics and telecommunication",
    "how much for geography and history", "how much is education in kiswahili", "evening fees for law", "i want to know the fees of my course", "what are the fees for my programme", "how much is my course", "fees of the course i want"],
  handler="prog_fees")
I("prog_duration", [
    "how long is law", "duration of data science", "how many years is computer science", "how long does accounting take",
    "how many years is the master of finance", "duration of the mba in marketing", "how long is the advanced diploma in construction technology",
    "how many years is b-tech", "length of the networking programme", "how long is education in english and french", "how many years to finish economics",
    "years needed for software engineering", "how long is the programme for land survey", "how many years is development studies",
    "how many years do i need for international relations", "how long does the msc take", "duration of biology and chemistry", "how many years for electrical technology"],
  handler="prog_duration")
I("prog_campus", [
    "is law available at gisenyi", "where can i study data science", "which campus offers biology and chemistry", "is accounting offered in kigali",
    "can i study networking at gisenyi", "do you offer computer science in gisenyi", "is the mba available in gisenyi", "where is economics taught",
    "which campus has software engineering", "is biology and chemistry only in kigali", "available at which campus for finance",
    "where is the master of governance offered", "is development studies offered in gisenyi", "can i do education in english and french at gisenyi"],
  handler="prog_campus")
I("prog_info", [
    "tell me about law programme", "do you offer data science", "do you have accounting", "i want to study economics",
    "information about software engineering", "what is the bachelor of finance", "details of networking programme",
    "do you offer an mba in human resource management", "is there a master of governance", "tell me about the advanced diploma in electrical technology",
    "do you offer civil engineering", "tell me about land survey engineering", "details about the b-tech in construction technology",
    "i am interested in international relations", "what about development studies", "tell me more about education in biology and chemistry",
    "do you have computer science", "do you offer the msc in internet systems", "info on procurement and supply chain management", "is there english and kinyarwanda",
    "i want to enroll in telecommunication technology", "do you teach electronics", "is there a programme in marketing", "can i study finance at ulk",
    "tell me about the master of development studies", "about mathematics and physics programme"],
  handler="prog_info")
I("fee_extremes", [
    "what is the cheapest programme", "which course is the most expensive", "cheapest degree at ulk", "most expensive programme",
    "which programme has the lowest fees", "highest tuition fee", "what is the lowest tuition", "cheapest course in gisenyi",
    "which degree costs the most", "lowest cost programme", "affordable programmes", "cheap courses", "what is the cheapest bachelor",
    "most costly programme", "which programmes are affordable", "which is the cheapest campus", "which course has the highest fee"],
  handler="fee_extremes")


# =============================================================== STUDENT PORTALS (links provided by ULK)
I("link_schoolgear", [
    "link to check my marks", "where can i check my marks", "how do i see my results", "exam eligibility", "am i eligible for exams",
    "where to check exam eligibility", "schoolgear link", "check my grades", "where are my results", "marks portal",
    "link for exam eligibility", "how to know if i can sit for exams", "give me the schoolgear link", "check results online",
    "where do i see my exam marks", "exam clearance", "fees clearance for exams", "can i see my transcript online", "how can i check my marks",
    "link to see my grades", "am i allowed to do the exam", "schoolgear", "where do i check if i can do exams", "see my cat and exam marks"],
  "🎓 You can check your **exam eligibility and marks** on SchoolGear:\n" + "https://ulk.schoolgear.co.rw")
I("link_attendance", [
    "where do i register for a course", "course registration link", "how do i register my courses online", "where can i check my attendance",
    "attendance percentage", "link to attendance", "check my attendance", "online course registration", "register modules",
    "where to register units", "attendance system", "how many classes have i attended", "course registration online", "attendance link",
    "where do i see my attendance percentage", "link to register for courses", "i want to register my courses", "my attendance rate",
    "attendance and course registration", "where to register for the semester courses"],
  "📝 Register for your courses online and check your **attendance percentage** here:\n" + "https://attendance.ulk.ac.rw")
I("link_elearning", [
    "elearning link", "e-learning link", "where is the elearning platform", "link to moodle", "online classes link",
    "where can i find course materials online", "give me the e-learning website", "how do i access e-learning", "lecture notes online",
    "ulk elearning", "learning platform", "access my online courses", "e-learning portal", "download notes", "link to the elearning",
    "i want to access the e-learning", "where do i find lecture notes", "online learning platform", "give me the elearning link", "student e-learning"],
  "💻 ULK **E-learning** platform:\n" + "https://elearningv2.ulk.ac.rw")
I("links_all", [
    "give me all the links", "student portal links", "ulk useful links", "what are the ulk online platforms", "student links",
    "list of student websites", "links for students", "online services for students", "portals", "student portal", "ulk portals",
    "what links should i use as a student", "all ulk links", "important links"],
  "🔗 **ULK student links:**\n• E-learning: https://elearningv2.ulk.ac.rw\n• SchoolGear (exam eligibility & marks): https://ulk.schoolgear.co.rw\n• Attendance & online course registration: https://attendance.ulk.ac.rw")


# =============================================================== ACADEMIC CALENDAR (data lives in academic_calendar.csv)
I("academic_calendar", [
    "academic calendar", "what is the academic calendar", "show me the academic calendar", "ulk calendar", "calendar 2026-2027",
    "when does the academic year start", "when does the semester start", "when does the new academic year begin", "when do classes begin",
    "when do classes start", "when does school start", "when is the first day of school", "when do lectures start", "start date of classes",
    "intake dates", "when is the next intake", "when is the january intake", "when is the september intake", "when is the june intake",
    "when are exams", "when are the exams", "exam dates", "examination period", "when is the assessment period", "teaching and assessment dates",
    "when is graduation", "graduation date", "when is the graduation ceremony", "graduation ceremony date", "when is graduation at gisenyi",
    "when are the holidays", "christmas holidays", "when is the break", "when is the next break", "school holidays", "public holidays",
    "when does the academic year end", "end of the academic year", "when do finalists finish classes", "when is the internship",
    "internship period", "deadline for defenses", "when is the defense deadline", "when does registration start", "important dates",
    "key dates this year", "what are the holidays", "are there holidays", "list of holidays", "what holidays does the university have", "is there a break in december", "when is christmas break", "holiday dates", "when is the easter break", "when is the long break", "vacation dates", "term dates", "when is induction", "when is the official opening", "when does the phd start"],
  handler="academic_calendar")


# =============================================================== DOCUMENTS NEEDED FOR REGISTRATION (provided by the university)
I("registration_documents", [
    "documents needed for registration", "what documents do i need to register", "documents required for registration at ulk",
    "what do i need to register", "what should i bring to register", "registration documents", "required documents for registration",
    "list of documents for registration", "what papers do i need to register", "documents to bring for registration",
    "registration requirements", "what are the documents needed to register at ulk", "checklist for registration", "do i need a passport to register",
    "do i need a visa to register", "what documents are required to enrol", "which documents must i submit", "documents for enrolment",
    "what do i need to bring on registration day", "papers needed for registration"],
  "📄 **Documents needed for registration at ULK:**\n1. Equivalence (for certificates from another country - www.irembo.gov.rw)\n2. Valid (up-to-date) passport\n"
  "3. Visa\n4. High school certificate\n5. Payment of the registration fees (45,000 Rwf)\n\n"
  "The ULK website also lists for registration: a notarized photocopy of your certificate, a completed registration form, four passport photos, a copy of your ID card and proof of payment of the registration fees. "
  "Late registration: write to the Admissions Committee, giving your reasons, within fifteen days of the end of the Registration Period.\n\nFor questions about your specific case, contact info@ulk.ac.rw.")


# =============================================================== FROM THE ULK WEBSITE (ulk.ac.rw, read Dec 2026)
I("phd_programme", [
    "do you offer a phd", "phd programme at ulk", "phd in business administration", "doctorate at ulk", "how long is the phd",
    "phd tuition fee", "phd requirements", "how much is the phd", "phd admission", "can i do a phd at ulk", "phd application fee",
    "phd specialisations", "doctoral programme", "ph.d programmes", "phd accounting finance management"],
  "🎓 **PhD in Business Administration** (ULK website):\n• Specialisations: Accounting, Finance, Management\n• Duration: 4 years - weekend classes - Kigali campus - English\n"
  "• Tuition: 12,000,000 RWF\n• Application fee: 100,000 RWF (non-refundable)\n• Requirements: a Master's degree in a relevant field (the site marks this as to be confirmed), a research concept note in your specialisation, "
  "academic transcripts and certificates, CV, research motivation letter, recommendation letters from at least two academic referees, national ID or passport, proof of payment of the application fee.\n"
  "• Process: choose a specialisation, prepare documents, apply through the online portal, then interview notification, admission decision and registration instructions.")
I("social_media", [
    "ulk facebook", "ulk twitter", "does ulk have social media", "ulk youtube channel", "social media pages of ulk", "follow ulk",
    "ulk on facebook", "ulk flickr", "where can i see ulk photos", "ulk social networks", "ulk news page", "facebook page of the university"],
  "🌐 **ULK online:**\n• Facebook: https://www.facebook.com/ulknews.ulk\n• Twitter/X: https://twitter.com/ulk_info\n• YouTube: https://www.youtube.com/channel/UCD0nQ8PBTdjfQp2CB8JlWtg\n"
  "• Flickr (photos): https://www.flickr.com/photos/143119478@N06/albums\n• Website: https://ulk.ac.rw")
I("online_resources", [
    "helpdesk support", "ulk helpdesk", "where can i get technical support", "ulk e-library", "digital repository", "where are the research papers",
    "ulk publications", "scientific journal of ulk", "online library resources", "ulk research journal", "e-library resources", "digital library links",
    "where can i find ebooks", "ulk support website", "student support portal"],
  "💻 **Online services (ULK website):**\n• Helpdesk support: https://support.ulk.ac.rw\n• E-library resources: https://ulk.ac.rw/e-library-resources/\n"
  "• Digital library: https://ulk.ac.rw/digital-library-2/ (links to Library Genesis and Perlego)\n• Digital repository (research): http://drepository.ulk.ac.rw:8080/xmlui/\n"
  "• Publications and scientific journal: https://ulk.ac.rw/publications/ and https://ulk.ac.rw/scientific-journals/\n"
  "For e-learning, marks and attendance, ask me for those links.")
I("intl_students", [
    "tell me about the introduction week", "what is the introduction week", "what is the orientation week for new students", "introduction week for new students", "what do new students do in the first week", "campus tour for new students", "international student help", "foreign student information", "what is the introduction week at ulk", "welcome week for new students",
    "i am an international student", "information for international students", "how do foreign students get a visa", "help for international students",
    "orientation for new students", "introduction week", "what happens in the first week", "student affairs office", "support for foreign students",
    "new student orientation", "who helps with visa", "is there an orientation week", "i come from another country what should i know"],
  "🌍 **International students (ULK website):**\n• The Office of Student Affairs helps international students obtain visas (ask me about the *visa recommendation letter* for the requirements).\n"
  "• New students, including international ones, join an **introduction week**: campus tour, overview of the departments and time to meet continuing students.\n"
  "• Accommodation: hostels at Gisenyi; at Kigali the university helps you find affordable housing nearby.\n• Admission needs the Ministry of Education requirements or the equivalence for foreigners.\nContact: info@ulk.ac.rw")
I("ulk_facts", [
    "how many teaching staff", "how many lecturers does ulk have", "how many computers does ulk have", "how many students get financial support",
    "ulk in numbers", "ulk statistics", "how many years has ulk existed", "ulk facts and figures", "number of lecturers", "how many staff",
    "how many students receive scholarships", "how big is ulk", "financial support for students"],
  "📊 **ULK in numbers (website):** founded in 1996 (28 years of operation shown) • 42,958 graduates • 211 teaching staff • 2,882 students receiving financial support • 1,326 computers.")

# =============================================================== VISA RECOMMENDATION LETTER (official announcement from the Directorate of Students Affairs, ULK & UPI)
I("visa_letter", [
    "requirements for visa recommendation letter", "how do i get a visa recommendation letter", "visa letter requirements", "visa recommendation letter",
    "i need a visa letter", "what do i need for a student visa letter", "documents for visa recommendation letter", "how to get a student visa",
    "student visa requirements", "how do international students apply for a visa", "visa letter", "where do i get a visa recommendation letter",
    "what documents for the visa letter", "i am an international student and need a visa", "recommendation letter for visa", "student visa application",
    "how can i get my student visa", "police clearance for visa letter", "visa application at ulk", "who applies for my student visa"],
  "🛂 **Requirements for the visa recommendation letter** (international students):\n1. Valid student ID card\n2. Tuition fees payment receipt\n"
  "3. Visa application fee payment receipt\n4. Original passport (physical copy)\n5. Police clearance certificate\n\n"
  "**Note:** all students must apply for their student visas through the university's authorized agent, as per immigration recommendation.")


# =============================================================== COURSE CATALOGUE (modules per year; data lives in course_catalogue.csv)
I("course_modules", [
    "what modules are in year 2 of software engineering", "list the courses for computer science software engineering year 1", "courses in year 3 software engineering",
    "software engineering modules", "what will i study in year 4 of software engineering", "course units for year 2 software engineering", "subjects in first year software engineering",
    "what are the modules of year 1", "list all modules for software engineering", "modules per year", "software engineering courses per year", "which courses do we study in year 2",
    "what do i study in third year", "modules for second year", "show me the modules of year 4", "what subjects are taught in year 1", "year 2 courses",
    "year 3 modules", "year 1 modules", "year 4 modules", "units of year 2", "course list for year 3", "what is taught in year 2 of software engineering",
    "which modules are in the final year", "modules in the first year of software engineering", "csse modules", "csse year 1 courses", "curriculum for software engineering",
    "what courses are in the software engineering programme", "do you have the list of courses for each year", "module list per year"],
  handler="course_modules")


# =============================================================== COURSE SEARCH BY TOPIC (semantic search over course_catalogue.csv)
I("course_search", [
    "which course teaches python", "where can i learn machine learning", "is there a module on cloud computing", "which course covers research methods",
    "modules about entrepreneurship", "which module covers statistics", "do you have a course on cyber security", "which programme teaches java",
    "where can i study databases", "is there a subject about ethics", "which module deals with mathematics", "i want to learn programming which course should i take",
    "which course has an internship", "is there a module on project management", "where do you teach networking security", "which courses cover english",
    "any course about web development", "is there a unit on the internet of things", "which module includes autocad", "find modules about research",
    "search courses about accounting software", "which year do we study artificial intelligence", "in which year is the dissertation", "which module teaches electronics",
    "do you teach mobile app development", "which courses talk about data analysis", "i am interested in cryptography which module", "is there a course on marketing",
    "which course can help me learn about business", "what module covers entrepreneurship and innovation"],
  handler="course_search")


# =============================================================== Q&A dataset (1,255 generated questions) - see kb_qa.py
import kb_qa as _qa
for _t in _qa.NEW_TAGS:
    I(_t, _qa.en_patterns(_t, 200), None, handler=_t)
for _it in INTENTS:
    if _it["tag"] not in _qa.NEW_TAGS:
        _extra = _qa.en_patterns(_it["tag"], 200)
        if _extra:
            _it["patterns"] = list(_it["patterns"]) + _extra

# ---- contrast phrases (added after the Q&A-dataset templates started to pull some older questions)
def _add(tag, pats):
    next(i for i in INTENTS if i["tag"] == tag)["patterns"] += pats


_add("contact", ["how can i get in touch with the administration", "contact the administration", "how do i reach the university administration",
                 "how can i get in touch with the university", "i want to get in touch with ulk"])
_add("out_of_scope", ["who won the football match yesterday", "football match", "who won the game last night", "who won the world cup", "what is the score of the match",
                      "did arsenal win", "who is winning the league"])
_add("prog_info", ["give me an overview of the software engineering degree", "give me an overview of the law degree", "what does the international relations degree involve",
                   "what does the accounting degree include", "overview of the data science degree", "what is the economics degree about"])
_add("founded", ["what year did ulk open its doors", "in which year was the university set up", "what year was ulk opened", "in what year did the university start"])
_add("user_sad", ["i am very worried about my results", "i am worried about my exam results", "i am scared of failing my exams", "i am anxious about my marks"])
_add("campuses", ["do you have a site in the north of the country", "is there a campus in the north", "do you have a campus in the west of rwanda"])
_add("refund", ["is it possible to get my tuition back", "can i get my tuition fees returned", "will you return my fees if i leave"])
_add("registration_fee", ["what is the application charge", "how much is the application fee", "how much do i pay to apply"])
_add("greeting", ["yo, anybody home?", "anybody there", "is anyone there", "hello is anyone here"])
