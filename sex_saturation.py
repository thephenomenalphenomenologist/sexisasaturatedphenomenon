"""Proposed formalization of the essay. Revise premises to match the final text."""
from proof import And, Implies, Is, Not, Same, Step, Theorem, check_all, report
from pathlib import Path

# The three descriptions the essay moves between. The checker treats them as
# different subjects unless a Same premise says otherwise.
EMBODIMENT = "Sex as lived embodiment"
FLESH = "Sex as lived flesh"
SUBJECT = "The sexed subject"

ABSOLUTE = "absolute according to relation"
IRREGARDABLE = "irregardable according to modality"

# Conclusions expose their subject; all other atoms are whole propositions.
Q = Is(EMBODIMENT, "unforeseeable according to quantity")
K = Is(EMBODIMENT, "unbearable according to quality")
R = Is(FLESH, ABSOLUTE)
M = Is(SUBJECT, IRREGARDABLE)
SATURATED = Is(EMBODIMENT, "a saturated phenomenon")

# The same relation and modality claims, restated of lived embodiment.
R_EMBODIMENT = Is(EMBODIMENT, ABSOLUTE)
M_EMBODIMENT = Is(EMBODIMENT, IRREGARDABLE)
FOUR_CONDITIONS = And(Q, K, R_EMBODIMENT, M_EMBODIMENT)

quantity = Theorem("QUANTITY: Unforeseeability", Q, (
    Step("Q1", Implies("Conceptual anticipation exhausts sex according to quantity.",
                      "Puberty's lived givenness is fully anticipatable."),
         "premise", note="Conceptual assumption: a proposed consequence of exhaustive anticipation."),
    Step("Q2", Not("Puberty's lived givenness is fully anticipatable."),
         "premise", note="Phenomenological claim: the lived arrival of puberty can exceed what is anticipated."),
    Step("Q3", Not("Conceptual anticipation exhausts sex according to quantity."),
         "MT", ("Q1", "Q2")),
    Step("Q4", Implies(Not("Conceptual anticipation exhausts sex according to quantity."), Q),
         "premise", note="Interpretive bridge: the essay must justify this reading of Marion's category of quantity."),
    Step("Q5", Q, "MP", ("Q4", "Q3")),
))

quality = Theorem("QUALITY: Unbearability", K, (
    Step("K1", Implies("Conceptual and quantitative accounts exhaust sex according to quality.",
                      "Measuring the bodily event exhausts the lived intensity of shame and blushing."),
         "premise", note="Conceptual assumption about what an exhaustive account would entail."),
    Step("K2", Not("Measuring the bodily event exhausts the lived intensity of shame and blushing."),
         "premise", note="Phenomenological claim: measurement does not exhaust lived experience; the Galenic account of heat is historical context, not proof of this claim."),
    Step("K3", Not("Conceptual and quantitative accounts exhaust sex according to quality."),
         "MT", ("K1", "K2")),
    Step("K4", Implies(Not("Conceptual and quantitative accounts exhaust sex according to quality."), K),
         "premise", note="Interpretive bridge: non-exhaustion must be defended as Marionian excess, not simply a measurement limitation."),
    Step("K5", K, "MP", ("K4", "K3")),
))

relation = Theorem("RELATION: Absoluteness", R, (
    Step("R1", Implies("External relations exhaustively constitute sex as lived flesh.",
                      "A complete account of external relations exhausts first-person givenness."),
         "premise", note="The essay's conditional concerning external relational determination."),
    Step("R2", Not("A complete account of external relations exhausts first-person givenness."),
         "premise", note="Phenomenological claim: auto-affection and feeling give the subject to itself."),
    Step("R3", Not("External relations exhaustively constitute sex as lived flesh."),
         "MT", ("R1", "R2")),
    Step("R4", Implies(Not("External relations exhaustively constitute sex as lived flesh."), R),
         "premise", note="Interpretive bridge: defend why this excess warrants absoluteness in Marion's sense."),
    Step("R5", R, "MP", ("R4", "R3")),
))

modality = Theorem("MODALITY: Irregardability", M, (
    Step("M1", Implies("The observer's gaze exhaustively constitutes the sexed subject.",
                      "The sexed subject remains within the observer's conditions of intelligibility."),
         "premise", note="The essay's conditional concerning constitution by the gaze."),
    Step("M2", Not("The sexed subject remains within the observer's conditions of intelligibility."),
         "premise", note="Phenomenological claim: an encounter can overturn those conditions; the essay considers encounters between women under patriarchal norms."),
    Step("M3", Not("The observer's gaze exhaustively constitutes the sexed subject."),
         "MT", ("M1", "M2")),
    Step("M4", Implies(Not("The observer's gaze exhaustively constitutes the sexed subject."), M),
         "premise", note="Interpretive bridge: defend the reversal of the gaze and the connection to the icon."),
    Step("M5", M, "MP", ("M4", "M3")),
))

saturation = Theorem("SATURATION: Bringing the categories together", SATURATED, (
    Step("S1", Q, "theorem", (quantity.name,)),
    Step("S2", K, "theorem", (quality.name,)),
    Step("S3", R, "theorem", (relation.name,)),
    Step("S4", M, "theorem", (modality.name,)),
    Step("I1", Same(FLESH, EMBODIMENT), "premise",
         note="Identity assumption: defend that lived flesh and lived embodiment name one phenomenon, so that what holds of sex under one description holds under the other."),
    Step("I2", Same(SUBJECT, EMBODIMENT), "premise",
         note="Identity assumption: defend that the sexed subject who is encountered and sex as lived embodiment are one phenomenon, not a person and an aspect of that person."),
    Step("S3a", R_EMBODIMENT, "Subst", ("S3", "I1")),
    Step("S4a", M_EMBODIMENT, "Subst", ("S4", "I2")),
    Step("S5", FOUR_CONDITIONS, "Conj", ("S1", "S2", "S3a", "S4a")),
    Step("S6", Implies(FOUR_CONDITIONS, SATURATED), "premise",
         note="Framework assumption: for the essay's interpretation of Marion, these four conditions jointly suffice for saturation of the same phenomenon."),
    Step("S7", SATURATED, "MP", ("S6", "S5")),
))

THEOREMS = (quantity, quality, relation, modality, saturation)

if __name__ == "__main__":
    results = check_all(THEOREMS)
    for name, result in results.items():
        print(f"PASS | {name} | {len(result.premises)} premise dependencies")
    if "--report" in __import__("sys").argv:
        path = Path(__file__).with_name("PROOF_REPORT.md")
        path.write_text(report(results), encoding="utf-8")
        print(f"Generated {path.name}")
