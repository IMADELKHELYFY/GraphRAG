import networkx as nx
import re

# importing the text needed
my_text = """
GraphRAG is a new method for AI retrieval. 
It uses KnowledgeGraphs to store data. 
PageRank helps identify important nodes in the graph.
Microsoft developed GraphRAG to improve RAG.
RAG uses vector similarity, but GraphRAG uses network analysis.
"""

# create the graph object
graph = nx.Graph()

# splitting the text into lines
lines = my_text.strip().split('\n')

for line in lines:
    # finding words that start with a capital letter using regex
    found_words = re.findall(r'\b[A-Z][a-zA-Z]*\b', line)
    
    # if we found more than one word, we connect them
    if len(found_words) > 1:
        for i in range(len(found_words)):
            for j in range(i + 1, len(found_words)):
                word1 = found_words[i]
                word2 = found_words[j]
                
                # checking if connection already exists
                if graph.has_edge(word1, word2):
                    graph[word1][word2]['weight'] += 1
                else:
                    graph.add_edge(word1, word2, weight=1)

# just checking nodes and edges
print("Nodes:", graph.nodes())
print("Edges:", graph.edges())

# calculating pagerank to see what is important
ranks = nx.pagerank(graph)

print("\n--- Scores ---")
# sorting the scores
sorted_ranks = sorted(ranks.items(), key=lambda x: x[1], reverse=True)
for item, value in sorted_ranks:
    print(f"{item}: {value:.4f}")

# function to search in the graph
def search(query):
    if query not in graph:
        return "Not found."
    
    # get neighbors
    neighbors = list(graph.neighbors(query))
    
    # sort them by importance
    neighbors.sort(key=lambda x: ranks[x], reverse=True)
    
    # making the result string
    result_str = f"Main: {query}\n"
    result_str += f"Connected: {', '.join(neighbors)}"
    
    return result_str

# testing it out
my_query = "GraphRAG"
output = search(my_query)

print("\n--- Result ---")
print(output)