import string
from collections import Counter
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.sentiment.vader import SentimentIntensityAnalyzer
import matplotlib.pyplot as plt

# Data Cleaning Steps:

# Read the text
text = open('read.txt', encoding='utf-8').read()

# convert the text into lowercase
lower_case = text.lower()

# remove punctuation
cleaned_text = lower_case.translate(str.maketrans('', '', string.punctuation))

# tokenized each words
tokenized_words = word_tokenize(cleaned_text, 'english')
# print(tokenized_words)

final_words = []

# iterate tokenized words one by one against stop words and add only non stop words.
for word in tokenized_words:
    if word not in stopwords.words('english'):
        final_words.append(word)

# print(final_words)

# NLP Emotion Algorithm
# 1) Check if the word in the final word list is also present in emotion.txt
#  - open the emotion file
#  - Loop through each line and clear it
#  - Extract the word and emotion using split

# 2) If word is present -> Add the emotion to emotion_list
# 3) Finally count each emotion in the emotion list

emotions_list = []
with open('emotions.txt', 'r') as file:
    for line in file:
        clear_line = line.replace("\n", "").replace(",", "").replace("'", "").strip()
        word, emotion = clear_line.split(':')
        # print('words = ' +word+ ' , emotions = '+emotion)

        if word in final_words:
            emotions_list.append(emotion)

w_counter = Counter(emotions_list)
print(w_counter)


def sentiment_analyse(sentiment_text):
    score = SentimentIntensityAnalyzer().polarity_scores(sentiment_text)
    print(score)
    neg = score['neg']
    pos = score['pos']

    if neg > pos:
        print("Negitive")
    elif pos > neg:
        print("Positive")
    else:
        print("Neutral")


sentiment_analyse(cleaned_text)

fig, ax1 = plt.subplots()
ax1.bar(w_counter.keys(), w_counter.values())
fig.autofmt_xdate()
plt.savefig('graph.png')
plt.show()
