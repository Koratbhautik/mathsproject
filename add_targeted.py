import random

first_names = [
    'John', 'Alice', 'Bob', 'Emma', 'Michael', 'Sarah', 'David', 'Emily',
    'James', 'Olivia', 'William', 'Sophia', 'Daniel', 'Isabella', 'Matthew',
    'Mia', 'Andrew', 'Charlotte', 'Rahul', 'Priya', 'Amit', 'Neha', 'Rohit',
    'Anjali', 'Vikram', 'Pooja', 'Arjun', 'Sneha', 'Raj', 'Meera', 'Krishna',
    'Chris', 'Jessica', 'Ryan', 'Ashley', 'Kevin', 'Megan', 'Brian', 'Lauren',
    'Mark', 'Tom', 'Hannah', 'Jack', 'Grace', 'Liam', 'Noah', 'Ella', 'Chloe',
    'Aarav', 'Diya', 'Ishaan', 'Ananya', 'Kabir', 'Zara', 'Yash', 'Palak',
    'Riya', 'Dhruv', 'Simran', 'Tanvi', 'Ayaan', 'Nisha', 'Vihan', 'Siddharth'
]

places = [
    'Mumbai', 'Delhi', 'Bangalore', 'Chennai', 'Kolkata', 'Pune', 'Hyderabad',
    'Ahmedabad', 'Surat', 'Vadodara', 'Jaipur', 'Lucknow', 'Indore', 'Bhopal',
    'New York', 'London', 'Paris', 'Tokyo', 'Sydney', 'Toronto', 'Berlin',
    'India', 'America', 'England', 'France', 'Japan', 'Australia', 'Canada',
    'Gujarat', 'Rajasthan', 'Kerala', 'Punjab', 'Maharashtra'
]

jobs = [
    'a student', 'an engineer', 'a doctor', 'a teacher', 'a programmer',
    'a developer', 'a scientist', 'a researcher', 'a manager', 'an artist',
    'a data scientist', 'a software engineer', 'a web developer', 'a professor'
]

ages = [str(i) for i in range(16, 35)]
hobbies = [
    'reading books', 'playing cricket', 'coding', 'watching movies',
    'listening to music', 'playing football', 'painting', 'cooking',
    'travelling', 'photography', 'gaming', 'dancing', 'singing',
    'writing', 'swimming', 'cycling', 'yoga', 'drawing', 'playing chess'
]
subjects = [
    'mathematics', 'statistics', 'physics', 'chemistry', 'biology',
    'computer science', 'data science', 'machine learning',
    'programming', 'economics', 'artificial intelligence', 'algorithms'
]
feelings = [
    'happy', 'excited', 'nervous', 'confident', 'tired', 'motivated',
    'curious', 'grateful', 'proud', 'optimistic', 'focused', 'relaxed',
    'great', 'wonderful', 'good', 'fine', 'excellent', 'amazing'
]
weather = [
    'sunny', 'cloudy', 'rainy', 'windy', 'hot', 'cold', 'pleasant',
    'humid', 'clear', 'cool', 'warm', 'breezy', 'foggy', 'stormy'
]
foods = [
    'pizza', 'rice', 'dal', 'roti', 'pasta', 'biryani', 'sandwich',
    'burger', 'idli', 'dosa', 'noodles', 'salad', 'soup', 'curry'
]
languages = [
    'Python', 'Java', 'C++', 'JavaScript', 'Hindi', 'English', 'Tamil'
]

sentences = []

# Generate directly — no set, just loop N times
N = 300

print("Generating targeted sentences...")
for _ in range(N):
    n = random.choice(first_names)
    p = random.choice(places)
    j = random.choice(jobs)
    a = random.choice(ages)
    h = random.choice(hobbies)
    s = random.choice(subjects)
    f = random.choice(feelings)
    w = random.choice(weather)
    fd = random.choice(foods)
    l = random.choice(languages)

    sentences += [
        # MY NAME IS
        "My name is {}.".format(n),
        "My name is {} and I am from {}.".format(n, p),
        "My name is {} and I am {}.".format(n, j),
        "My name is {} and I am {} years old.".format(n, a),
        "My name is {} and I love {}.".format(n, h),
        "Hi my name is {}.".format(n),
        "Hello my name is {}.".format(n),
        "My name is {} and I study {}.".format(n, s),
        "My name is {} and I live in {}.".format(n, p),
        "My name is {} nice to meet you.".format(n),
        "My name is {} what is your name.".format(n),

        # I AM
        "I am {} years old.".format(a),
        "I am from {}.".format(p),
        "I am {}.".format(j),
        "I am feeling {} today.".format(f),
        "I am studying {}.".format(s),
        "I am {} today.".format(f),
        "I am very {} about my project.".format(f),
        "I am passionate about {}.".format(s),
        "I am learning {} every day.".format(s),

        # I LIKE / I LOVE
        "I like {}.".format(h),
        "I like {} very much.".format(h),
        "I like to study {}.".format(s),
        "I like eating {}.".format(fd),
        "I love {}.".format(h),
        "I love to eat {}.".format(fd),
        "I love studying {}.".format(s),
        "I love {} very much.".format(h),
        "I really like {} a lot.".format(h),

        # I WORK / I STUDY
        "I work as {}.".format(j),
        "I work in {}.".format(p),
        "I study {}.".format(s),
        "I study {} at university.".format(s),
        "I code in {} every day.".format(l),
        "I am currently learning {}.".format(s),

        # THE WEATHER IS
        "The weather is {} today.".format(w),
        "The weather is very {} outside.".format(w),
        "The weather in {} is {} today.".format(p, w),
        "Today the weather is {} and pleasant.".format(w),

        # TODAY I
        "Today I studied {} for two hours.".format(s),
        "Today I enjoyed {} with my friends.".format(h),
        "Today I felt very {} all day.".format(f),
        "Today I completed my {} assignment.".format(s),
        "Today I learned about {} in class.".format(s),

        # SHE IS / HE IS
        "She is from {}.".format(p),
        "She is {} years old.".format(a),
        "She is very {} today.".format(f),
        "He is from {}.".format(p),
        "He is {} years old.".format(a),
        "He is very {} today.".format(f),
        "{} is from {} and is {}.".format(n, p, j),

        # I ENJOY / MY HOBBY IS
        "I enjoy {}.".format(h),
        "I enjoy {} every weekend.".format(h),
        "My hobby is {}.".format(h),
        "My hobby is {} and I love it.".format(h),

        # HOW ARE YOU
        "How are you doing today.",
        "I am doing well thank you.",
        "I am fine thank you for asking.",
        "I feel {} and ready to work.".format(f),
        "I am doing really well today.",

        # I THINK / I BELIEVE
        "I think {} is very important.".format(s),
        "I think {} is a great subject.".format(s),
        "I believe that {} is the future.".format(s),
        "I believe {} is very useful.".format(s),

        # I WAS BORN
        "I was born in {}.".format(p),
        "I was born in {} and grew up there.".format(p),
        "I was born in {} and I love it.".format(p),

        # I LIVE IN
        "I live in {}.".format(p),
        "I live in {} with my family.".format(p),
        "I currently live in {}.".format(p),
    ]

random.shuffle(sentences)

with open(r'd:\Maths Project\corpus\sample_corpus.txt', 'a', encoding='utf-8') as f:
    f.write('\n')
    f.write('\n'.join(sentences))

print("Done! Added {} sentences.".format(len(sentences)))
with open(r'd:\Maths Project\corpus\sample_corpus.txt', encoding='utf-8') as f:
    total = sum(1 for _ in f)
print("Total corpus lines: {}".format(total))
