Rule-Based English Grammar & Semantic Engine
---------
Overview:
---------
This project is a rule-based English grammar and semantic parsing engine written in Python.

It performs:

- POS tagging
- Clause parsing
- AST construction
- Tense and aspect detection
- Agreement checking
- Passive voice detection
- Semantic role extraction
- Logical negation handling
- Automated unit testing

The system integrates syntactic parsing with compositional semantics using an Abstract Syntax Tree (AST).
----------------
Architecture:
----------------
Pipeline:

Text
 → Tokenization
 → POS Tagging
 → Clause Parsing
 → AST Construction
 → Semantic Role Extraction
 → Logical Interpretation


The engine uses structured AST nodes (Sentence, VP, NP, Negation) to maintain clean separation between syntax and semantics.
----------
Example:
----------
Input:

They did not eat cake


Output:

{'AGENT': 'They',
 'ACTION': 'eat',
 'PATIENT': 'cake',
 'NEGATED': True}
------------
How to Run:
-------------
 →  From the project directory:

python main.py

 →  To run tests:

python -m unittest discover tests
-------------------
Logical Evaluation
-------------------
The engine evaluates sentences against a simple world model,
supporting:

- Active voice
- Passive voice (normalized to active form)
- Logical negation
- Truth-value evaluation
---------------------------
Project Structure:
---------------------------
grammar_engine/
├── ast_nodes.py
├── grammar_parser.py
├── lexicon.py
├── semantics.py
├── main.py
└── tests/
    └── test_engine.py
-------------------------------
What This Project Demonstrates:
-------------------------------
- Abstract Syntax Tree design
- Modular Python architecture
- Separation of syntax and semantics
- Recursive compositional interpretation
- Automated testing
- Clean project structure