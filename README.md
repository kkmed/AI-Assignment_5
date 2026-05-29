# Artificial Intelligence & Semantic Systems: Assignment 5

## Part 1: Tic-Tac-Toe Search Algorithms

In this section, we implemented four different search algorithms to play Tic-Tac-Toe. Each algorithm is written in its own self-contained Python file. The game is played directly in the terminal, where a human player plays against the AI.

### Minimax Search (minimax.py)
This is a standard recursive search that looks at all possible moves on the board. It scores the board depending on whether the AI wins, loses, or draws. It also uses a depth-based scoring factor so that the AI prefers to win quickly or prolong a losing game as much as possible.

### Alpha-Beta Search (alpha_beta.py)
This algorithm behaves exactly like the minimax search but is much faster. It uses alpha and beta parameters to stop searching branches that are guaranteed to be worse than paths already checked, which saves computer processing time.

### Heuristic Alpha-Beta Search (heuristic_alpha_beta.py)
For this algorithm, we limited the lookahead depth to 2 moves. Because the search is cut off before reaching a terminal game state, we wrote a simple heuristic function that scores the open paths on the board to guess how favorable a position is for the AI.

### Monte-Carlo Tree Search (mcts.py)
This is a simulation-based algorithm. Instead of analyzing the whole game tree, it runs many random simulated playouts from the current board state. It uses the UCT formula to decide which nodes to select, expand, simulate, and backpropagate.

---

## Part 2: Semantic Web Travel Planner

In this section, we designed an AI travel planner that works with a domain knowledge base. 

### The Knowledge Base (kb.ttl)
We represented our travel ontology and instance data in a Turtle file. It defines classes like travel interests, destinations, and dining spots, along with properties connecting them. For example, it lists specific attractions, their entry costs, their ratings, and dining options that pair well with different categories.

### The Travel Agent (travel_agent.py)
This Python program uses the rdflib library to load the knowledge base in memory. It asks the user for their travel interest and a maximum spending budget. Then, it executes a SPARQL query to retrieve matching destinations and dining choices, programmatically groups them into itinerary options, calculates the final cost, and displays the options that fit the budget.

---

## Part 3: Knowledge Graphs and Construction Tools

Knowledge Graphs represent information using nodes for entities and edges for relationships. They are built on the Resource Description Framework standard, where every statement is represented as a subject-predicate-object triple.

### Tabular Databases vs. Ontologies vs. Knowledge Graphs
Traditional relational databases store data in flat, rigid tables and columns, requiring explicit join operations. Ontologies represent the abstract logic, defining classes and rules of a domain. Knowledge Graphs combine both by populating the abstract ontology with concrete data points linked together in a highly flexible network.

### Tools for Building Graphs
*   **Protégé**: This is an open-source desktop software developed by Stanford. It is the main tool used for modeling OWL ontologies, allowing developers to define classes, properties, and constraints visually.
*   **RDFLib**: A Python package used to create, parse, modify, and query RDF data programmatically.
*   **GraphDB**: A dedicated semantic database (Triplestore) optimized for loading large ontologies and executing SPARQL queries.
*   **Neo4j**: A popular property graph database that is very fast for querying connected paths but does not natively enforce semantic web logic.

---

## Part 4: Bayesian Networks

Bayesian Networks are graphical models that represent variables and their conditional dependencies using a Directed Acyclic Graph. We selected and implemented a standard example to demonstrate how they work.

### The Student Network
We modeled a simple network representing a student's academic scenario. The network has five variables: course difficulty, student intelligence, the grade received, standard SAT score, and whether the student gets a recommendation letter. In this network, course difficulty and student intelligence affect the grade. Student intelligence also affects the SAT score. Finally, the grade directly determines the quality of the recommendation letter.

### Implementation and Inference (bayesian_network.py)
We used the pgmpy library to construct this network. The script defines the graph structure and assigns a conditional probability table to each node. It uses the Variable Elimination method to run inference queries. The code demonstrates three kinds of queries: causal reasoning (calculating the chance of a good letter given high intelligence), diagnostic reasoning (calculating the chance the course was hard given a bad grade), and intercausal reasoning (showing how learning that the exam was hard explains away the bad grade and affects the intelligence probability).

---

## Project Execution

All dependencies can be installed using pip:
```bash
pip install rdflib pgmpy
```

Each Python program can be run directly from the terminal:
```bash
python minimax.py
python alpha_beta.py
python heuristic_alpha_beta.py
python mcts.py
python travel_agent.py
python bayesian_network.py
```
