import re

# Load stopwords
def load_stopwords(path): # Load stopwords from the specified file and return a set of stopwords
    # Use the specified stopwords list
    stopwords = {"a", "is", "the", "of", "all", "and", "to", "can", "be", "as", "once", "for", "at", "am", "are", "has", "have", "had", "up", "his", "her", "in", "on", "no", "we", "do"}
    return stopwords


# Tokenization
def tokenize(text):
    return re.findall(r'\b\w+\b', text) # Use regex to find all words in the text, where a word is defined as a sequence of alphanumeric characters (including underscores) bounded by word boundaries


# Simple stemming
def simple_stem(word):
    if word.endswith("ing"): # If the word ends with "ing", we remove the "ing" suffix to get the stem
        return word[:-3]
    elif word.endswith("ed"): # If the word ends with "ed", we remove the "ed" suffix to get the stem
        return word[:-2]
    elif word.endswith("s"): # If the word ends with "s", we remove the "s" suffix to get the stem (this is a very simple pluralization rule)
        return word[:-1]
    return word


# Full preprocessing pipeline
def preprocess(text, stopwords): # Preprocess the input text by converting it to lowercase, tokenizing it, removing stopwords, and applying simple stemming to each token
    text = text.lower()
    tokens = tokenize(text) # Tokenize the text to get a list of tokens

    tokens = [t for t in tokens if t not in stopwords] # Remove stopwords from the list of tokens
    tokens = [simple_stem(t) for t in tokens] # Apply simple stemming to each token in the list of tokens

    return tokens