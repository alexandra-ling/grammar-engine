from grammar_parser import extract_clause_parts
from semantics import extract_semantic_roles, evaluate_truth
from lexicon import lexicon
sentences = [
    "They eat cake",
    "They did not eat cake",
    "The dog was chased"
]

for s in sentences:
    tree = extract_clause_parts(s, lexicon)
    roles = extract_semantic_roles(tree)
    truth = evaluate_truth(roles)

    print("Sentence:", s)
    print("AST:", tree)
    print("Semantics:", roles)
    print("Truth value:", truth)
    print("-" * 40)