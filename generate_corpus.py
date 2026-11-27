import random

# ── Names ──
first_names = [
    'John', 'Alice', 'Bob', 'Emma', 'Michael', 'Sarah', 'David', 'Emily',
    'James', 'Olivia', 'William', 'Sophia', 'Daniel', 'Isabella', 'Matthew',
    'Mia', 'Andrew', 'Charlotte', 'Joseph', 'Amelia', 'Rahul', 'Priya',
    'Amit', 'Neha', 'Rohit', 'Anjali', 'Vikram', 'Pooja', 'Arjun', 'Sneha',
    'Raj', 'Meera', 'Krishna', 'Deepa', 'Suresh', 'Kavita', 'Ramesh', 'Sunita',
    'Chris', 'Jessica', 'Ryan', 'Ashley', 'Kevin', 'Megan', 'Brian', 'Lauren',
    'Mark', 'Stephanie', 'Steve', 'Rachel', 'Tom', 'Hannah', 'Jack', 'Grace',
    'Liam', 'Avery', 'Noah', 'Ella', 'Ethan', 'Chloe', 'Lucas', 'Lily'
]

places = [
    'Mumbai', 'Delhi', 'Bangalore', 'Chennai', 'Kolkata', 'Pune', 'Hyderabad',
    'New York', 'London', 'Paris', 'Tokyo', 'Sydney', 'Toronto', 'Berlin',
    'India', 'America', 'England', 'France', 'Japan', 'Australia', 'Canada',
    'Gujarat', 'Rajasthan', 'Kerala', 'Punjab', 'Maharashtra', 'Uttar Pradesh'
]

jobs = [
    'a student', 'an engineer', 'a doctor', 'a teacher', 'a programmer',
    'a developer', 'a scientist', 'a researcher', 'a manager', 'an artist',
    'a designer', 'a writer', 'a data scientist', 'a software engineer',
    'a machine learning engineer', 'a web developer', 'a professor',
    'a nurse', 'an entrepreneur', 'a business analyst'
]

ages = [str(i) for i in range(18, 45)]

hobbies = [
    'reading books', 'playing cricket', 'coding', 'watching movies',
    'listening to music', 'playing football', 'painting', 'cooking',
    'travelling', 'photography', 'gaming', 'dancing', 'singing',
    'writing', 'swimming', 'cycling', 'hiking', 'yoga', 'meditation'
]

subjects = [
    'mathematics', 'statistics', 'physics', 'chemistry', 'biology',
    'computer science', 'data science', 'machine learning', 'artificial intelligence',
    'programming', 'economics', 'history', 'geography', 'English', 'Hindi'
]

languages = [
    'Python', 'Java', 'C++', 'JavaScript', 'Hindi', 'English', 'Tamil',
    'Telugu', 'Marathi', 'Bengali', 'French', 'Spanish', 'German'
]

feelings = [
    'happy', 'excited', 'nervous', 'confident', 'tired', 'motivated',
    'curious', 'grateful', 'proud', 'optimistic', 'focused', 'relaxed'
]

general_subjects = [
    'The student', 'The teacher', 'The doctor', 'The engineer', 'The scientist',
    'The programmer', 'The researcher', 'The developer', 'The manager', 'The team',
    'People', 'Everyone', 'The government', 'The company', 'The community'
]

verbs = [
    'learns', 'studies', 'works', 'reads', 'writes', 'thinks', 'creates',
    'builds', 'develops', 'analyzes', 'solves', 'finds', 'uses', 'helps',
    'improves', 'processes', 'predicts', 'trains', 'evaluates', 'understands'
]

verbs_base = [
    'learn', 'study', 'work', 'read', 'write', 'think', 'create',
    'build', 'develop', 'analyze', 'solve', 'find', 'use', 'help',
    'improve', 'process', 'predict', 'train', 'evaluate', 'understand'
]

objects = [
    'the problem', 'the solution', 'the data', 'the model', 'the result',
    'the system', 'the application', 'the algorithm', 'the concept', 'the method',
    'the theory', 'the analysis', 'the project', 'the task', 'the goal',
    'new features', 'better results', 'accurate predictions', 'complex problems'
]

adjectives = [
    'important', 'useful', 'powerful', 'complex', 'simple', 'efficient',
    'accurate', 'fast', 'large', 'small', 'modern', 'advanced', 'basic',
    'popular', 'common', 'new', 'great', 'excellent', 'interesting', 'intelligent'
]

adverbs = [
    'quickly', 'easily', 'carefully', 'efficiently', 'accurately',
    'effectively', 'successfully', 'automatically', 'continuously', 'rapidly',
    'always', 'usually', 'often', 'sometimes', 'constantly', 'gradually'
]

tech_nouns = [
    'machine learning', 'deep learning', 'artificial intelligence', 'data science',
    'natural language processing', 'neural networks', 'probability', 'statistics',
    'mathematics', 'algorithms', 'programming', 'Python', 'Flask', 'databases',
    'Markov chains', 'bigrams', 'trigrams', 'language models', 'text analysis',
    'web development', 'software engineering', 'computer vision', 'robotics'
]

sentences = set()

# ── INTRO / NAME sentences ──────────────────────────
def name_sentences():
    name = random.choice(first_names)
    place = random.choice(places)
    job = random.choice(jobs)
    age = random.choice(ages)
    hobby = random.choice(hobbies)
    subject = random.choice(subjects)
    lang = random.choice(languages)
    feeling = random.choice(feelings)
    templates = [
        "My name is {}.".format(name),
        "My name is {} and I am from {}.".format(name, place),
        "My name is {} and I am {}.".format(name, job),
        "My name is {} and I am {} years old.".format(name, age),
        "My name is {} and I love {}.".format(name, hobby),
        "Hi my name is {}.".format(name),
        "Hello my name is {}.".format(name),
        "My name is {} and I study {}.".format(name, subject),
        "My name is {} and I work as {}.".format(name, job),
        "I am {} and my name is {}.".format(job, name),
        "My name is {} and I know {}.".format(name, lang),
        "My name is {} and I feel {} today.".format(name, feeling),
        "My name is {} and I am from {} city.".format(name, place),
        "My name is {} and I enjoy {}.".format(name, hobby),
        "My name is {} and my hobby is {}.".format(name, hobby),
        "My name is {} and I am a student of {}.".format(name, subject),
    ]
    return random.choice(templates)

# ── I AM sentences ──────────────────────────────────
def i_am_sentences():
    name = random.choice(first_names)
    place = random.choice(places)
    job = random.choice(jobs)
    age = random.choice(ages)
    feeling = random.choice(feelings)
    subject = random.choice(subjects)
    templates = [
        "I am {} years old.".format(age),
        "I am from {}.".format(place),
        "I am {}.".format(job),
        "I am {} and I love coding.".format(job),
        "I am feeling {} today.".format(feeling),
        "I am studying {}.".format(subject),
        "I am a student at a university in {}.".format(place),
        "I am passionate about {}.".format(subject),
        "I am working on a project related to {}.".format(subject),
        "I am {} and I live in {}.".format(job, place),
        "I am good at {}.".format(subject),
        "I am learning {} every day.".format(subject),
    ]
    return random.choice(templates)

# ── WHERE ARE YOU FROM sentences ────────────────────
def from_sentences():
    place = random.choice(places)
    name = random.choice(first_names)
    templates = [
        "I am from {}.".format(place),
        "{} is from {}.".format(name, place),
        "She is from {}.".format(place),
        "He is from {}.".format(place),
        "We are from {}.".format(place),
        "I belong to {}.".format(place),
        "My hometown is {}.".format(place),
        "I was born in {}.".format(place),
        "I grew up in {}.".format(place),
        "I currently live in {}.".format(place),
        "I have been living in {} for many years.".format(place),
    ]
    return random.choice(templates)

# ── HOW ARE YOU sentences ────────────────────────────
def how_are_you():
    feeling = random.choice(feelings)
    templates = [
        "I am doing well thank you.",
        "I am feeling {} today.".format(feeling),
        "I am {} and doing great.".format(feeling),
        "How are you doing today.",
        "I am fine thank you for asking.",
        "I feel {} and ready to work.".format(feeling),
        "I am doing really well today.",
        "Everything is going well for me.",
        "I am not feeling well today.",
        "I am {} and very motivated.".format(feeling),
    ]
    return random.choice(templates)

# ── WHAT DO YOU DO sentences ─────────────────────────
def what_do_you_do():
    job = random.choice(jobs)
    subject = random.choice(subjects)
    hobby = random.choice(hobbies)
    lang = random.choice(languages)
    templates = [
        "I work as {}.".format(job),
        "I am {}.".format(job),
        "I study {}.".format(subject),
        "I love {}.".format(hobby),
        "I enjoy {} in my free time.".format(hobby),
        "I code in {} every day.".format(lang),
        "I am currently learning {}.".format(subject),
        "I specialize in {}.".format(subject),
        "My work involves {}.".format(subject),
        "I have been working as {} for two years.".format(job),
    ]
    return random.choice(templates)

# ── GENERAL KNOWLEDGE sentences ─────────────────────
def general_sentences():
    s = random.choice(general_subjects)
    v = random.choice(verbs)
    o = random.choice(objects)
    adv = random.choice(adverbs)
    adj = random.choice(adjectives)
    n = random.choice(tech_nouns)
    templates = [
        "{} {} {} {}.".format(s, v, o, adv),
        "{} is {} for {}.".format(n.capitalize(), adj, o),
        "It is {} to {} {}.".format(adj, random.choice(verbs_base), o),
        "{} can {} {} using {}.".format(s, random.choice(verbs_base), o, n),
        "The goal of {} is to {} {} {}.".format(n, random.choice(verbs_base), o, adv),
        "Without {}, it is difficult to {} {}.".format(n, random.choice(verbs_base), o),
        "{} and {} are both {} concepts.".format(n.capitalize(), random.choice(tech_nouns), adj),
        "Many people {} {} {} every day.".format(random.choice(verbs_base), o, adv),
        "{} makes it {} to {} {}.".format(n.capitalize(), adj, random.choice(verbs_base), o),
        "In order to {} {}, we need {}.".format(random.choice(verbs_base), o, n),
    ]
    return random.choice(templates)

# ── DAILY LIFE sentences ─────────────────────────────
def daily_life():
    hobby = random.choice(hobbies)
    place = random.choice(places)
    name = random.choice(first_names)
    feeling = random.choice(feelings)
    templates = [
        "Today I went to school and learned something new.",
        "I woke up early in the morning and felt {}.".format(feeling),
        "She went to {} for her vacation.".format(place),
        "He is {} because he finished his project.".format(feeling),
        "They spent the evening {}.".format(hobby),
        "We had a great time {} together.".format(hobby),
        "I completed my homework before dinner.",
        "The weather in {} is very pleasant.".format(place),
        "{} called me and we talked for a long time.".format(name),
        "I had a productive day working on my project.",
        "She loves {} and does it every weekend.".format(hobby),
        "He wakes up at six in the morning every day.",
        "We visited {} during the summer holidays.".format(place),
        "I ate breakfast and then went to college.",
        "The teacher explained the concept very clearly.",
        "I solved a difficult problem in mathematics today.",
        "She got full marks in her statistics exam.",
        "He is preparing for his final semester exams.",
        "I practice coding for two hours every day.",
        "My friend and I study together in the library.",
    ]
    return random.choice(templates)

# ── OPINION sentences ────────────────────────────────
def opinion_sentences():
    subject = random.choice(subjects)
    n = random.choice(tech_nouns)
    adj = random.choice(adjectives)
    templates = [
        "I think {} is very {} and useful.".format(subject, adj),
        "In my opinion {} is the most {} subject.".format(subject, adj),
        "I believe that {} is the future of technology.".format(n),
        "I think everyone should learn {}.".format(subject),
        "I feel that {} is very {} to understand.".format(n, adj),
        "In my view {} helps solve real world problems.".format(n),
        "I strongly believe that {} is {} for everyone.".format(subject, adj),
        "I think {} is becoming more {} every year.".format(n, adj),
        "Many experts believe that {} is {}.".format(n, adj),
        "I agree that {} is an {} field to work in.".format(subject, adj),
    ]
    return random.choice(templates)

# ── GENERATE ALL ────────────────────────────────────
generators = [
    name_sentences,    # 25% weight on name sentences
    name_sentences,
    name_sentences,
    i_am_sentences,
    i_am_sentences,
    from_sentences,
    how_are_you,
    what_do_you_do,
    what_do_you_do,
    general_sentences,
    general_sentences,
    daily_life,
    daily_life,
    opinion_sentences,
]

print("Generating 50000 sentences...")
while len(sentences) < 50000:
    fn = random.choice(generators)
    sentences.add(fn())

with open(r'd:\Maths Project\corpus\sample_corpus.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(sentences))

print("Done! Total sentences: {}".format(len(sentences)))
