import unittest
from dataclasses import replace
from proof import And, Implies, Not, ProofError, Step, Theorem, check, check_all
from sex_saturation import THEOREMS, saturation, quantity

class TestProofs(unittest.TestCase):
    def test_essay(self):
        results = check_all(THEOREMS)
        self.assertEqual(len(results), 5)
        self.assertEqual(len(results[saturation.name].premises), 13)

    def test_bad_mt(self):
        steps = (
            Step("1", Implies("p", "q"), "premise", note="test assumption"),
            Step("2", Not("p"), "premise", note="test assumption"),
            Step("3", Not("q"), "MT", ("1", "2")),
        )
        with self.assertRaises(ProofError):
            check(Theorem("denying the antecedent", Not("q"), steps))

    def test_bad_mp(self):
        steps = (
            Step("1", Implies("p", "q"), "premise", note="test assumption"),
            Step("2", "q", "premise", note="test assumption"),
            Step("3", "p", "MP", ("1", "2")),
        )
        with self.assertRaises(ProofError):
            check(Theorem("affirming the consequent", "p", steps))

    def test_forward_reference(self):
        with self.assertRaises(ProofError):
            check_all((saturation, quantity))

    def test_wrong_thesis(self):
        with self.assertRaises(ProofError):
            check(replace(quantity, thesis="An unrelated proposition"))

    def test_missing_premise_justification(self):
        with self.assertRaises(ProofError):
            check(Theorem("p", "p", (Step("1", "p", "premise"),)))

    def test_bad_conjunction(self):
        steps = (
            Step("1", "p", "premise", note="test assumption"),
            Step("2", "q", "premise", note="test assumption"),
            Step("3", And("p", "r"), "Conj", ("1", "2")),
        )
        with self.assertRaises(ProofError):
            check(Theorem("invalid conjunction", And("p", "r"), steps))

if __name__ == "__main__":
    unittest.main()
