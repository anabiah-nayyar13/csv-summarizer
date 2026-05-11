import csv
from collections import Counter
import string

# Take CSV file name from user
file_name = input("Enter CSV file name: ")
# Read CSV file
text = ""
with open(file_name, "r") as file:
    reader = csv.reader(file)
    # Skip header row
    next(reader)
    # Read all rows
    for row in reader:
        # Combine all columns into one text
        for data in row:
            text = text + " " + data

# Split into sentences
sentences = text.split(".")
# Convert to lowercase
clean_text = text.lower()
# Remove punctuation
for symbol in string.punctuation:
    clean_text = clean_text.replace(symbol, "")
# Convert into words
words = clean_text.split()
# words to ignore
stop_words = [
    "the", "is", "a", "an", "and", "of", "to", "in", "on",
    "for", "with", "at", "by", "from", "it", "this", "that",
    "as", "are", "was", "were", "be", "has", "have", "had"
]

# Store important words
filtered_words = []
for word in words:
    if word not in stop_words:
        filtered_words.append(word)
# Count word frequency
word_frequency = Counter(filtered_words)
# Score sentences
sentence_scores = {}
for sentence in sentences:
    sentence_words = sentence.lower().split()
    score = 0
    for word in sentence_words:
        word = word.strip(string.punctuation)
        if word in word_frequency:
            score = score + word_frequency[word]
    sentence_scores[sentence] = score

# Sort sentences
top_sentences = sorted(
    sentence_scores,
    key=sentence_scores.get,
    reverse=True
)

# Print summary
print("\n           SUMMARY")

for sentence in top_sentences[:3]:
    if sentence.strip() != "":
        print(sentence.strip() + ".")
