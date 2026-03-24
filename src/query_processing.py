# This module contains functions for processing boolean queries on the inverted index.
def AND(a, b):
    return list(set(a) & set(b)) # Use set intersection to find common documents

def OR(a, b):
    return list(set(a) | set(b)) # Use set union to combine documents from both lists

def NOT(all_docs, a):
    return list(set(all_docs) - set(a)) # Use set difference to find documents that are in all_docs but not in a

# Process the query and return a list of tokens and operators
from preprocessing import simple_stem

def preprocess_query(query, stopwords):
    # Remove _set from query
    query = query.replace('_set', '')
    
    # Handle phrases: split by spaces, but treat multi-word as AND
    # For simplicity, split and process each word
    words = query.split()
    
    processed = []
    for w in words:
        w = w.lower()
        if w in ["and", "or", "not"]:
            processed.append(w.upper())
        elif "/" in w:
            # Proximity
            processed.append(w)
        elif w.startswith("(") or w.endswith(")"):
            # Handle parentheses
            processed.append(w)
        else:
            # Remove stopwords and stem
            if w not in stopwords:
                w = simple_stem(w)
                processed.append(w)
    
    return processed

# Proximity query: find documents where t1 and t2 appear within k words of each other
def proximity_query(t1, t2, k, pos_index):
    result = []

    if t1 not in pos_index or t2 not in pos_index: # If either term is not in the positional index, we can return an empty list immediately
        return []

    docs1 = pos_index[t1] # Get the documents and positions for term t1 from the positional index
    docs2 = pos_index[t2] # Get the documents and positions for term t2 from the positional index

    # Find the common documents that contain both terms
    common_docs = set(docs1.keys()) & set(docs2.keys())

    # For each common document, check if the positions of t1 and t2 are within k words of each other
    for doc in common_docs:
        for p1 in docs1[doc]:
            for p2 in docs2[doc]:
                if abs(p1 - p2) <= k:
                    result.append(doc)
                    break

    return list(set(result))

# Function to evaluate a subquery
def evaluate_subquery(tokens, inv_index, all_docs):
    if not tokens:
        return []
    
    # Expand tokens to insert AND between consecutive terms
    expanded = []
    for i, token in enumerate(tokens):
        if isinstance(token, list):
            expanded.append(token)
        elif token in ["AND", "OR", "NOT"]:
            expanded.append(token)
        else:
            expanded.append(token)
            if i < len(tokens) - 1 and tokens[i+1] not in ["AND", "OR", "NOT", ")"] and not isinstance(tokens[i+1], list):
                expanded.append("AND")
    
    # Now evaluate
    result = []
    op = None
    for token in expanded:
        if isinstance(token, list):
            postings = token
        elif token in ["AND", "OR", "NOT"]:
            op = token
        else:
            postings = inv_index.get(token, [])
        
        if op is None:
            result = postings
        elif op == "AND":
            result = AND(result, postings)
        elif op == "OR":
            result = OR(result, postings)
        elif op == "NOT":
            postings = NOT(all_docs, postings)
            result = AND(result, postings)
        op = None
    
    return result

# Function to parse and evaluate query with parentheses
def parse_and_evaluate(tokens, inv_index, all_docs):
    # Remove parentheses and evaluate subexpressions
    while "(" in tokens:
        start = tokens.index("(")
        end = start + 1
        count = 1
        while end < len(tokens) and count > 0:
            if tokens[end] == "(":
                count += 1
            elif tokens[end] == ")":
                count -= 1
            end += 1
        sub_tokens = tokens[start+1:end-1]
        sub_result = parse_and_evaluate(sub_tokens, inv_index, all_docs)
        tokens = tokens[:start] + [sub_result] + tokens[end:]
    
    return evaluate_subquery(tokens, inv_index, all_docs)

# Main function to execute a query on the inverted index and positional index
def execute_query(query, inv_index, pos_index, all_docs, stopwords):
    tokens = preprocess_query(query, stopwords) # Preprocess the query to get the list of tokens and operators, which includes converting to lowercase, removing stopwords, stemming, and keeping operators and proximity queries as is 

    # Proximity
    if "/" in query:
        parts = query.split()
        if len(parts) >= 3:
            t1 = parts[0].lower()
            if t1 not in stopwords:
                t1 = simple_stem(t1)
            t2 = parts[1].lower()
            if t2 not in stopwords:
                t2 = simple_stem(t2)
            k_part = parts[2]
            if '/' in k_part:
                k = int(k_part.split('/')[1])
                result = proximity_query(t1, t2, k, pos_index)
            else:
                result = []
        else:
            result = []
    else:
        # Handle boolean queries with parentheses
        result = parse_and_evaluate(tokens, inv_index, all_docs)
    
    # Sort and unique, convert to int if needed
    result = list(set(result))
    result = sorted([int(doc.split('_')[1].split('.')[0]) for doc in result])
    return result