"""Minimal declarative propositional proof checker (Python 3.10+)."""
from dataclasses import dataclass

Formula = str | tuple

def Not(p: Formula) -> Formula:
    return ("not", p)

def Implies(p: Formula, q: Formula) -> Formula:
    return ("implies", p, q)

def And(*parts: Formula) -> Formula:
    return ("and", *parts)

def Is(subject: str, predicate: str) -> Formula:
    """A claim whose subject the checker can see: subject is predicate."""
    return ("is", subject, predicate)

def Same(a: str, b: str) -> Formula:
    """Two descriptions name the same phenomenon."""
    return ("same", a, b)

def well_formed(f: Formula) -> bool:
    if isinstance(f, str):
        return bool(f.strip())
    if not isinstance(f, tuple) or not f:
        return False
    op, *args = f
    if op in ("is", "same"):  # arguments are names or predicates, not formulas
        return len(args) == 2 and all(isinstance(a, str) and a.strip() for a in args)
    return (
        ((op == "not" and len(args) == 1)
         or (op == "implies" and len(args) == 2)
         or (op == "and" and len(args) >= 2))
        and all(well_formed(a) for a in args)
    )

@dataclass(frozen=True)
class Step:
    label: str
    statement: Formula
    rule: str
    by: tuple[str, ...] = ()
    note: str = ""

@dataclass(frozen=True)
class Theorem:
    name: str
    thesis: Formula
    proof: tuple[Step, ...]

@dataclass(frozen=True)
class Result:
    theorem: Theorem
    premises: dict[str, Step]

class ProofError(ValueError):
    pass

def check(theorem: Theorem, established: dict[str, Result] | None = None) -> Result:
    """Check every inference; retain all assumptions, including imported ones."""
    established = {} if established is None else established
    known: dict[str, Formula] = {}
    premises: dict[str, Step] = {}
    if not well_formed(theorem.thesis):
        raise ProofError("Malformed thesis")
    if not theorem.proof:
        raise ProofError("Empty proof")
    for step in theorem.proof:
        def require(condition: bool, reason: str) -> None:
            if not condition:
                raise ProofError(f"{theorem.name}/{step.label}: {reason}")

        require(step.label not in known, "duplicate step label")
        require(well_formed(step.statement), "malformed formula")
        if step.rule == "premise":
            require(not step.by, "premise cannot cite a derivation")
            require(bool(step.note.strip()), "premise needs a justification or classification")
            premises[f"{theorem.name}:{step.label}"] = step
        elif step.rule == "theorem":
            require(len(step.by) == 1, "cite exactly one established theorem")
            require(step.by[0] in established, "unverified or forward theorem reference")
            result = established[step.by[0]]
            require(step.statement == result.theorem.thesis, "cited thesis does not match")
            premises.update(result.premises)
        else:
            require(all(ref in known for ref in step.by), "unknown or forward step reference")
            refs = tuple(known[ref] for ref in step.by)
            if step.rule == "MP":
                # p -> q; p; therefore q
                require(len(refs) == 2, "MP needs two citations")
                require(refs[0] == Implies(refs[1], step.statement),
                        "MP needs p -> q followed by p, with conclusion q")
            elif step.rule == "MT":
                # p -> q; not q; therefore not p
                require(len(refs) == 2, "MT needs two citations")
                conditional = refs[0]
                require(isinstance(conditional, tuple) and conditional[0] == "implies",
                        "first citation must be a conditional")
                _, p, q = conditional
                require(refs[1] == Not(q) and step.statement == Not(p),
                        "MT needs p -> q followed by not q, with conclusion not p")
            elif step.rule == "Conj":
                require(len(refs) >= 2 and step.statement == And(*refs),
                        "conjunction must contain each cited statement in order")
            elif step.rule == "Subst":
                # a is F; a and b are the same phenomenon; therefore b is F
                require(len(refs) == 2, "Subst needs two citations")
                claim, identity = refs
                require(claim[0] == "is" and identity[0] == "same",
                        "Subst needs a subject-predicate claim followed by an identity")
                _, subject, predicate = claim
                _, a, b = identity
                require((subject == a and step.statement == Is(b, predicate))
                        or (subject == b and step.statement == Is(a, predicate)),
                        "Subst may only exchange the two subjects named in the identity")
            else:
                raise ProofError(f"{theorem.name}/{step.label}: unknown rule {step.rule}")
        known[step.label] = step.statement
    if theorem.proof[-1].statement != theorem.thesis:
        raise ProofError(f"{theorem.name}: final step is not the declared thesis")
    return Result(theorem, premises)

def check_all(theorems: tuple[Theorem, ...]) -> dict[str, Result]:
    verified = {}
    for theorem in theorems:
        if theorem.name in verified:
            raise ProofError(f"Duplicate theorem: {theorem.name}")
        verified[theorem.name] = check(theorem, verified)
    return verified

def render(f: Formula) -> str:
    if isinstance(f, str):
        return f
    op, *args = f
    if op == "is":
        return f"{args[0]} is {args[1]}."
    if op == "same":
        return f"{args[0]} is the same phenomenon as {args[1][0].lower() + args[1][1:]}."
    if op == "not":
        return f"NOT ({render(args[0])})"
    if op == "implies":
        return f"({render(args[0])}) -> ({render(args[1])})"
    if op == "and":
        return " AND ".join(f"({render(a)})" for a in args)
    raise ValueError("Invalid formula")

def report(results: dict[str, Result]) -> str:
    lines = ["# Sex as a Saturated Phenomenon — Proof Companion", "",
             "Validity is conditional on the listed premises. The checker does not establish their truth.", ""]
    for result in results.values():
        theorem = result.theorem
        lines += [f"## {theorem.name}", "", f"**Thesis:** {render(theorem.thesis)}", ""]
        for s in theorem.proof:
            citation = f" by {', '.join(s.by)}" if s.by else ""
            lines.append(f"- **{s.label}** — {render(s.statement)} [{s.rule}{citation}]")
            if s.note:
                lines.append(f"  - {s.note}")
        lines += ["", f"**Inference check:** PASS. Depends on {len(result.premises)} explicit premises.", ""]
        lines += ["**Premise dependencies:** " + ", ".join(result.premises), ""]
    return "\n".join(lines)
