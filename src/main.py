from preprocessing import * # Import all functions from the preprocessing module, which includes functions for loading stopwords, tokenizing text, simple stemming, and a full preprocessing pipeline that combines these steps.
from indexing import * # Import all functions from the indexing module, which includes functions for loading documents, building an inverted index, and building a positional index.
from query_processing import * # Import all functions from the query_processing module, which includes functions for processing boolean queries (AND, OR, NOT), preprocessing queries, handling proximity queries, and executing queries on the inverted index and positional index.


# Main function to load data, build indices, and execute queries in a loop
def main():
    stopwords = load_stopwords("../data/stopword-list.txt") # Load stopwords from the specified file to get a set of stopwords that will be used in preprocessing and query processing
    docs = load_documents("../data/speeches") # Load all text documents from the specified folder to get a dictionary of document IDs to their text content, which will be used for building the inverted index and positional index, as well as for executing queries

    inv_index = build_inverted_index(docs, stopwords) # Build an inverted index from the loaded documents and stopwords, where each term maps to a list of document IDs that contain that term, which will be used for executing boolean queries
    pos_index = build_positional_index(docs, stopwords) # Build a positional index from the loaded documents and stopwords, where each term maps to a dictionary of document IDs to lists of positions where the term appears in that document, which will be used for executing proximity queries

    all_docs = list(docs.keys()) # Get a list of all document IDs from the loaded documents, which will be used for executing NOT queries to find documents that do not contain certain terms

    while True:
        query = input("Enter query: ")
        # Check for exit condition
        if query.lower() == "exit":
            break
        # Execute the query and get the result, which will be a list of document IDs that match the query based on the inverted index and positional index
        result = execute_query(query, inv_index, pos_index, all_docs, stopwords)

        print("Result:", result) # Print the result of the query execution, which is a list of document IDs that match the query, to the console for the user to see

if __name__ == "__main__":
    main()