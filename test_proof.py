import unittest
from dataclasses import replace
from proof import And, Implies, Is, Not, ProofError, Same, Step, Theorem, check, check_all
from sex_saturation import EMBODIMENT, THEOREMS, saturation, quantity

class TestProofs(unittest.TestCase):
    def test_essay(self):
        results = check_all(THEOREMS)
        self.assertEqual(len(results), 5)
        self.assertEqual(len(results[saturation.name].premises), 15)

    def test_one_subject_throughout_saturation(self):
        framework = next(s for s in saturation.proof if s.label == "S6")
        _, conditions, conclusion = framework.statement
        subjects = {claim[1] for claim in (*conditions[1:], conclusion)}
        self.assertEqual(subjects, {EMBODIMENT})

    def test_saturation_needs_each_identity(self):
        for label, original in (("S3a", "S3"), ("S4a", "S4")):
            with self.subTest(label):
                # Use the claim about the original subject, without the identity.
                steps = tuple(
                    replace(s, by=tuple(original if ref == label else ref for ref in s.by))
                    for s in saturation.proof if s.label != label
                )
                with self.assertRaisesRegex(ProofError, "conjunction"):
                    check_all((*THEOREMS[:-1], replace(saturation, proof=steps)))

    def test_subst(self):
        def attempt(claim, identity, conclusion):
            return check(Theorem("substitution", conclusion, (
                Step("1", claim, "premise", note="test assumption"),
                Step("2", identity, "premise", note="test assumption"),
                Step("3", conclusion, "Subst", ("1", "2")),
            )))
        attempt(Is("a", "F"), Same("a", "b"), Is("b", "F"))
        attempt(Is("b", "F"), Same("a", "b"), Is("a", "F"))
        for bad in (
            (Is("a", "F"), Same("a", "b"), Is("c", "F")),   # unrelated subject
            (Is("c", "F"), Same("a", "b"), Is("b", "F")),   # identity about others
            (Is("a", "F"), Same("a", "b"), Is("b", "G")),   # predicate changed
            (Is("a", "F"), Implies("a", "b"), Is("b", "F")),  # not an identity
            ("a is F", Same("a", "b"), Is("b", "F")),       # subject not exposed
        ):
            with self.subTest(bad), self.assertRaisesRegex(ProofError, "Subst"):
                attempt(*bad)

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
