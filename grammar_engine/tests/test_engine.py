import unittest
from grammar_parser import extract_clause_parts
from semantics import extract_semantic_roles
from lexicon import lexicon

class TestGrammarEngine(unittest.TestCase):

    def test_transitive(self):
        tree = extract_clause_parts("They eat cake", lexicon)
        roles = extract_semantic_roles(tree)

        self.assertEqual(roles["AGENT"], "They")
        self.assertEqual(roles["PATIENT"], "cake")
        self.assertNotIn("NEGATED", roles)

    def test_negation(self):
        tree = extract_clause_parts("They did not eat cake", lexicon)
        roles = extract_semantic_roles(tree)

        self.assertTrue(roles["NEGATED"])
        self.assertEqual(roles["ACTION"], "eat")

    def test_passive(self):
        tree = extract_clause_parts("The dog was chased", lexicon)
        roles = extract_semantic_roles(tree)

        self.assertEqual(roles["VOICE"], "passive")
        self.assertEqual(roles["PATIENT"], "The dog")

    def test_passive_truth(self):
        tree = extract_clause_parts("The dog was chased", lexicon)
        roles = extract_semantic_roles(tree)
        from semantics import evaluate_truth
        truth = evaluate_truth(roles)

        self.assertTrue(truth)

if __name__ == "__main__":
    unittest.main()