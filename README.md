# sexisasaturatedphenomenon
A Mizar-inspired computational companion to a phenomenological essay on sex as a saturated phenomenon. Uses Python to formalize arguments through explicit premises, inference rules, and theorem dependencies, exploring Marion's four categories while distinguishing logical validity from phenomenological justification.
Rules

### | Rule | Meaning |
| --- | --- |
| premise | An explicitly accepted, unproved assumption, with a note about its philosophical status |
| MP | Modus ponens: P implies Q; P; therefore Q |
| MT | Modus tollens: P implies Q; not Q; therefore not P |
| Conj | Conjunction: combine the cited statements with AND |
| theorem | Cite the exact thesis of an earlier checked theorem, retaining its premise dependencies |

The notation `Not(P)`, `Implies(P, Q)` and `And(P, Q)` represents structured formulas rather than parsing logical connectives from prose.

### Why five theorems?

1. **Quantity** — puberty and the limits of anticipation.
2. **Quality** — shame, blushing and the limits of measurement.
3. **Relation** — flesh, auto-affection and first-person givenness.
4. **Modality** — the encounter that challenges the observer's gaze.
5. **Saturation** — the conjunction of the preceding conditions plus an explicit framework premise.

### What the program does and does not establish

The program checks the stated inference rules for these propositional arguments. It does not prove that the essay's assumptions are true, that all four phenomenological claims apply universally, or that the proposed framework accurately interprets Marion. In particular, a failure of an exhaustive account is not automatically the presence of saturated intuition: each category contains an explicit interpretive bridge that deserves independent defense. The final sufficiency premise also requires philosophical justification.

This is a **proposed formalization**, not an edition or quotation of the essay or of Marion. The atoms are whole propositions; quantifiers, modality and phenomenological concepts are not semantically modeled. A stronger formalization could introduce predicate logic, shared subjects or explicit contexts to address scope. Add page-specific citations and revise language to match the published essay before treating this companion as authoritative.
