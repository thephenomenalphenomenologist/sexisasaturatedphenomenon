"""Proposed formalization of the essay. Revise premises to match the final text."""
from proof import And, Implies, Not, Step, Theorem, check_all, report
from pathlib import Path

# Each atom is a proposition, not a predicate or a measurement.
Q = "Sex as lived embodiment is unforeseeable according to quantity."
K = "Sex as lived embodiment is unbearable according to quality."
R = "Sex as lived flesh is absolute according to relation."
M = "The sexed subject is irregardable according to modality."
SATURATED = "Sex as lived embodiment is a saturated phenomenon."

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
    Step("S5", And(Q, K, R, M), "Conj", ("S1", "S2", "S3", "S4")),
    Step("S6", Implies(And(Q, K, R, M), SATURATED), "premise",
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
