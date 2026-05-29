# Artificial Intelligence & Semantic Systems: Assignment 5

This repository contains the complete codebase and technical documentation for Assignment 5. The submission covers four distinct areas of Artificial Intelligence: advanced game-tree search algorithms, Semantic Web ontology-driven planning, Knowledge Graph methodologies, and probabilistic graphical models (Bayesian Networks).
---

## Part 1: Tic-Tac-Toe Search Algorithms

This section implements four distinct game-playing agents for the classic game of Tic-Tac-Toe (3x3). Each search algorithm is implemented in a separate, self-contained Python script including its own board representation, terminal user interface, and game loop.

### 1. Algorithms Implemented

*   **Minimax (`minimax.py`)**: 
    An exact, depth-first search that recursively explores the entire game tree. It evaluates nodes using a depth-adjusted score (where it prefers winning in fewer moves and losing in more moves) to encourage the AI to win in fewer moves or prolong a losing game.
*   **Alpha-Beta Pruning (`alpha_beta.py`)**: 
    Implements standard minimax optimized with alpha (the best score the maximizer is guaranteed) and beta (the best score the minimizer is guaranteed). It prunes subtrees as soon as a branch is proved worse than a previously evaluated path, significantly reducing search time while maintaining mathematical equivalence to full minimax.
*   **Heuristic Alpha-Beta Search (`heuristic_alpha_beta.py`)**: 
    To demonstrate bounded search, this algorithm limits lookahead to a depth of 2. Non-terminal leaf nodes at the depth limit are evaluated using a static heuristic function. The function computes scores for all 8 lines (rows, columns, diagonals):
    *   Line with 3 'X's: +100; 2 'X's and 1 empty: +10; 1 'X' and 2 empty: +1.
    *   Opposite negative scores for 'O'.
    *   Mixed lines (containing both 'X' and 'O'): 0.
*   **Monte-Carlo Tree Search (`mcts.py`)**: 
    A simulation-based search algorithm that dynamically builds a search tree using 1000 playout iterations per move. Each iteration consists of four sequential steps:
    1.  *Selection*: Traversing fully expanded nodes using the Upper Confidence Bound for Trees (UCT) formula, which balances a node's win-rate (exploitation) with an exploration value determined by how often the node's parent has been visited relative to the node itself.
    2.  *Expansion*: Adding an unvisited child state.
    3.  *Simulation (Rollout)*: Running a random playout from the new node to a terminal state.
    4.  *Backpropagation*: Back-propagating visit counts and win-rewards (1.0 for win, 0.5 for draw) up to the root.

### 2. Verification & Testcases
Since Tic-Tac-Toe is a zero-sum game with perfect information, two optimal agents playing against each other will always result in a draw. The following terminal testcases verify this behavior across all four algorithms:

#### Minimax vs. Minimax Testcase
When simulating two Minimax agents starting with an empty board, the game results in a perfect draw after 9 moves:
```
 X |   |   
-----------
   | O |   
-----------
   |   |   

 X | X | O 
-----------
   | O |   
-----------
 X |   |   

 X | X | O 
-----------
 O | O | X 
-----------
 X | O | X 

It's a draw!
```

#### MCTS vs. MCTS Testcase
MCTS runs 1000 random rollouts per move selection. The stochastic sampling converges to a perfect defensive draw:
```
   |   |   
-----------
   | O |   
-----------
 X |   |   

 X | O |   
-----------
 O | O | X 
-----------
 X | X | O 

It's a draw!
```

---

## Part 2: Semantic Web-Based Travel Planner

This section implements an AI-based travel planner that queries a custom domain ontology to generate personalized travel schedules under a user-defined budget.

### 1. Semantic Architecture
Instead of storing data in a traditional relational database, the system uses a **Semantic Web Ontology** represented in **Turtle (`.ttl`)** format and queries it using **SPARQL**.

```
                       [ User Preferences & Budget ]
                                    │
                                    ▼
       [ travel_agent.py ] ── SPARQL ──► [ kb.ttl (OWL Ontology) ]
                                    │
                                    ▼
                     [ Personalized Itinerary Plan ]
                     [ & Package Cost Assessment   ]
```

### 2. The Ontology Schema & Knowledge Graph (`kb.ttl`)
The `kb.ttl` file defines a formal Web Ontology Language (OWL) schema alongside instances (the Knowledge Graph):
*   **Ontology Classes**: `TravelInterest`, `Destination`, and `DiningOption`.
*   **Object Properties**: `ex:hasCategory` (linking a destination to a travel interest) and `ex:pairsWithInterest` (linking a dining spot to a travel interest).
*   **Datatype Properties**: `ex:hasName` (string), `ex:hasCost` (integer), and `ex:hasRating` (float).
*   **Semantic Bridges**: Dining options are not hardcoded to attractions. Instead, they pair automatically based on the underlying category. E.g., `ex:SteakHouse` is semantically mapped to pair with `ex:WineLover`.

### 3. Implementation and Cost Assessment (`travel_agent.py`)
The Python script loads the Turtle file in-memory using `rdflib` and takes user interest (Wine Tasting, Nature, or History) and a maximum budget as inputs.
1.  **SPARQL Queries**: Executed to pull matching destinations and dining options.
2.  **Cost Assessment & Scheduling**: Programmatically pairs attractions and dining spots to form a logical morning/afternoon itinerary, calculates the total package cost, checks it against the user's budget, and outputs a surplus report.

---

## Part 3: Knowledge Graphs & Construction Tools

This section explores the theoretical foundations of Knowledge Graphs (KGs) and evaluates standard tools utilized to model, build, and store them.

### 1. Theoretical Distinction

*   **Relational Databases (RDBMS)** store data in rigid, tabular rows and columns. Relationships are calculated at query execution time via costly SQL JOIN operations, and they support no built-in semantic reasoning.
*   **Ontologies** serve as the abstract, formal schema of a domain. They define classes, relationships (object properties), attributes (datatype properties), and logical rules/constraints without holding the physical data instances.
*   **Knowledge Graphs (KGs)** represent the unified combination of the abstract ontology schema populated with real-world interlinked instances (nodes and edges). KGs use a highly flexible graph model, allowing semantic engines to traverse nodes and automatically infer new, implicit relationships using the ontology's rules.

### 2. Tool Evaluation

*   **Modeling (Ontology Design)**:
    *   *Protégé*: An open-source desktop tool developed by Stanford. It is the academic standard for building OWL ontologies, defining classes/properties, and debugging logical consistency using reasoners like HermiT.
*   **Coding & API Libraries**:
    *   *RDFLib*: A Python library used for creating, parsing, and querying RDF triples. Ideal for lightweight, developer-focused, in-memory graph operations and executing SPARQL queries directly within Python scripts.
*   **Storage (Triplestores & Graph Databases)**:
    *   *Ontotext GraphDB*: An enterprise W3C-compliant RDF Triplestore. It excels in semantic reasoning and SPARQL query performance, offering visual graph relation rendering.
    *   *Neo4j*: The leading property graph database. It stores properties directly on nodes and edges and uses the Cypher query language, optimized for high-performance path traversals rather than formal description logic.

---

## Part 4: Bayesian Networks

This section explores probabilistic graphical modeling using Bayesian Networks and implements the classic **Student Network** to demonstrate exact probabilistic inference.

### 1. Structural Concept & Modeling
A Bayesian Network is a Directed Acyclic Graph (DAG) representing joint probability distributions over a set of random variables. By utilizing conditional independence, the joint probability distribution of all variables can be factorized into a product of simpler, local conditional probabilities of each variable given only its direct parent nodes.

We chose to implement the classic **Student Network**, which models the relationships between:
*   `Difficulty` (D): Course difficulty (easy vs. hard).
*   `Intelligence` (I): Student intelligence (low vs. high).
*   `Grade` (G): Grade received (A, B, or C). Depends on Difficulty and Intelligence.
*   `SAT` (S): Standardized test score (low vs. high). Depends on Intelligence.
*   `Letter` (L): Recommendation letter quality (bad vs. good). Depends on Grade.

### 2. Implementation (`bayesian_network.py`)
Implemented using the `pgmpy` Python library. The program represents the structure as a `DiscreteBayesianNetwork`, declares the Conditional Probability Tables (CPTs) for all five nodes, and performs exact inference using **Variable Elimination**.

### 3. Inference Queries & Testcases
Executing `bayesian_network.py` returns mathematically precise posterior probabilities that verify three distinct reasoning types:

#### Causal Reasoning (Prediction)
*   *Query*: P(Letter | Intelligence = High)
*   *Observation*: Given the student has high intelligence, the probability of obtaining a good recommendation letter is **76.77%**.
```
+-----------+---------------+
| Letter    |   phi(Letter) |
+===========+===============+
| Letter(0) |        0.2323 |
+-----------+---------------+
| Letter(1) |        0.7677 |
+-----------+---------------+
```

#### Diagnostic Reasoning (Abduction)
*   *Query*: P(Difficulty | Grade = C)
*   *Observation*: Given the student received a 'C', the probability that the course was actually hard (Difficulty = Hard) is **62.93%**.
```
+---------------+-------------------+
| Difficulty    |   phi(Difficulty) |
+===============+===================+
| Difficulty(0) |            0.3707 |
+---------------+-------------------+
| Difficulty(1) |            0.6293 |
+---------------+-------------------+
```

#### Intercausal Reasoning (Explaining Away)
*   *Query A*: P(Intelligence | Grade = C)
    *   *Result*: Given a bad grade ('C'), the probability that the student has low intelligence is high (**92.11%**).
*   *Query B*: P(Intelligence | Grade = C, Difficulty = Hard)
    *   *Result*: If we then discover that the exam was extremely hard, this *explains away* the bad grade, decreasing the probability of low intelligence back to **89.09%** (and raising high intelligence from 7.89% to 10.91%).
```
+-----------------+---------------------+
| Intelligence    |   phi(Intelligence) |
+=================+=====================+
| Intelligence(0) |              0.8909 |
+-----------------+---------------------+
| Intelligence(1) |              0.1091 |
+-----------------+---------------------+
```

---

## Project Structure & Setup

### Requirements
*   Python 3.10+
*   Dependencies: `pip install rdflib pgmpy`

### Running the Programs
All files can be run independently using the terminal:
```bash
# Game Search Algorithms
python minimax.py
python alpha_beta.py
python heuristic_alpha_beta.py
python mcts.py

# Semantic Travel Planner
python travel_agent.py

# Bayesian Networks
python bayesian_network.py
```
