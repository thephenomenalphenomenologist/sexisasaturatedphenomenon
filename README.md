# sexisasaturatedphenomenon
A Mizar-inspired computational companion to a phenomenological essay on sex as a saturated phenomenon. Uses Python to formalize arguments through explicit premises, inference rules, and theorem dependencies, exploring Marion's four categories while distinguishing logical validity from phenomenological justification.

The argument comes in two versions: one in Python, and one in the Mizar proof language.

### Read the argument

[proof_report.md](proof_report.md) is the generated, human-readable proof. Read the four category theorems first, then the final saturation theorem.

### Two versions

| | Python | Mizar |
| --- | --- | --- |
| Argument | `sex_saturation.py` | `mizar/sexsat.miz` |
| Checked by | `proof.py`, included here | The independent Mizar verifier |
| Premises | Steps marked `premise` | Conditions listed under `provided` |
| Inference rules | Named and checked at each step | Checked, but named only in comments |
| Earlier theorems | Cited with `theorem` | Cited with `from` |

Step labels match across both files: Q2 in Python is Q2 in Mizar. If you revise a premise in one version, revise it in the other.

### Run the Python version

Python 3.10 or newer, standard library only:

```bash
python sex_saturation.py
python -m unittest -v
python sex_saturation.py --report
```

The last command writes a fresh copy of the report as `PROOF_REPORT.md`. Each proof step references previously checked statements by label. An imported theorem carries its original premise dependencies into the final result.

### Run the Mizar version

Install Mizar from https://mizar.uwb.edu.pl/system/, then:

```bash
cd mizar
mizf sexsat
```

No reported errors means every inference was accepted. Mizar writes errors into the `.miz` file as comments beginning `::>`, and creates several working files beside it that do not need to be committed. The file name must stay at eight characters or fewer.

Each theorem is written as a Mizar `scheme`, because schemes allow propositions to be left undefined. The final scheme lists all thirteen premises.

### Rules in the Python version

| Rule | Meaning |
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

### What the checkers do and do not establish

Both versions check the inferences for these propositional arguments. They do not prove that the essay's assumptions are true, that all four phenomenological claims apply universally, or that the proposed framework accurately interprets Marion. In particular, a failure of an exhaustive account is not automatically the presence of saturated intuition: each category contains an explicit interpretive bridge that deserves independent defense. The final sufficiency premise also requires philosophical justification.

This is a **proposed formalization**, not an edition or quotation of the essay or of Marion. The atoms are whole propositions; quantifiers, modality and phenomenological concepts are not semantically modeled. A stronger formalization could introduce predicate logic, shared subjects or explicit contexts to address scope. Add page-specific citations and revise language to match the published essay before treating this companion as authoritative.

### Adapt for another essay

Keep `proof.py` unchanged, create another Python module containing named `Theorem` and `Step` instances, and call `check_all`. Give each premise a note that indicates whether it is textual, empirical, phenomenological, conceptual or interpretive. Label every inference. Add tests targeting the mistakes you want the checker to reject.

This checker is deliberately small: it validates the supported rules rather than searching for arbitrary mathematical proofs.
