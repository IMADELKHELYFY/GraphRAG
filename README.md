# GraphRAG vs Simple RAG

This project explores the difference between traditional RAG (Retrieval-Augmented Generation) and the newer GraphRAG approach.

## Simple RAG (Vector Search)
Simple RAG works by splitting text into small chunks and converting them into numerical vectors. When a user asks a question, the system finds the chunks that are mathematically "closest" or most similar to the question.
*   **How it works:** Keywords and similarity.
*   **Strengths:** Fast, easy to implement, great for retrieving specific facts.
*   **Weaknesses:** It struggles to "connect the dots" between different documents. It might find two separate facts but fail to understand how they are related.

## GraphRAG (Knowledge Graphs)
GraphRAG doesn't just store text; it builds a structured **network** (Knowledge Graph) of entities (people, places, concepts) and their relationships. It uses algorithms like PageRank to determine which concepts are most important.
*   **How it works:** Entities, relationships, and network structures.
*   **Strengths:** Excellent at answering complex questions that require synthesizing information from multiple sources. It understands the "bigger picture."
*   **Weaknesses:** More complex to set up and requires more computational power to build the graph.

![GraphRAG Process Diagram](GraphRAG.png)

## Summary of Differences
| Feature | Simple RAG | GraphRAG |
| :--- | :--- | :--- |
| **Data Structure** | List of text chunks (vectors) | Network of nodes and edges |
| **Retrieval Method** | Mathematical similarity | Traversing relationships |
| **Best For** | Direct questions ("What is X?") | Complex reasoning ("How does X affect Y?") |

## Resources & Links
Here are some great resources to learn more:

*   [Video: GraphRAG Explained](https://www.youtube.com/watch?v=knDDGYHnnSI)
*   [Neo4j GenAI Ecosystem](https://neo4j.com/labs/genai-ecosystem/)
*   [Video: Deep Dive into GraphRAG](https://www.youtube.com/watch?v=Aw7iQjKAX2k)
*   [Memgraph: What is GraphRAG?](https://memgraph.com/blog/what-is-graphrag)
