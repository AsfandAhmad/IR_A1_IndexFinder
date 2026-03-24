import os
from preprocessing import preprocess

def load_documents(folder_path): # Load all text documents from the specified folder and return a dictionary of doc_id to text
    docs = {}

    for file in os.listdir(folder_path): # Iterate through all files in the specified folder
        if file.endswith(".txt"):
            with open(os.path.join(folder_path, file), 'r', encoding='utf-8') as f:    # Open each text file in the folder and read its contents
                docs[file] = f.read()

    return docs

# Build inverted index
def build_inverted_index(docs, stopwords):  # Build an inverted index from the documents, where each term maps to a list of document IDs that contain that term
    index = {}

    for doc_id, text in docs.items(): # Iterate through each document and its text in the loaded documents
        tokens = preprocess(text, stopwords) # Preprocess the text to get the list of tokens, which includes converting to lowercase, tokenizing, removing stopwords, and applying simple stemming

        for token in set(tokens):
            if token not in index: # If the token is not already in the inverted index, we initialize an empty list for that token
                index[token] = []
            index[token].append(doc_id)

    return index

# Positional index
def build_positional_index(docs, stopwords): # Build a positional index from the documents, where each term maps to a dictionary of document IDs to lists of positions where the term appears in that document
    pos_index = {}

    for doc_id, text in docs.items():
        tokens = preprocess(text, stopwords) # Preprocess the text to get the list of tokens

        for pos, token in enumerate(tokens): # Iterate through each token and its position in the list of tokens
            if token not in pos_index: # If the token is not already in the positional index, we initialize an empty dictionary for that token
                pos_index[token] = {}

            if doc_id not in pos_index[token]: # If the document ID is not already in the dictionary for that token, we initialize an empty list for that document ID
                pos_index[token][doc_id] = []

            pos_index[token][doc_id].append(pos) # Append the position of the token in the document to the list of positions for that token and document

    return pos_index