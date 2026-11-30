"""Compile typed layout relations (configs/interfaces.md §3) into VizAssert `define-test` assertions.

This is the ONLY place where relation semantics are encoded for the solver; scripts/oracle_check.py
implements the same semantics over browser boxes. All VizAssert-based methods (M1, M2, M4, M4nr)
use this compiler, so they differ only in which relations they check.

Conventions:
* boxes are border boxes: `(left b)` = Cassius `left-border` + x offset, etc.
* non-overlap is the separating-axis test. VizAssert's built-in `overlaps` is not used: it compares margin
  edges without relative-position offsets and misses overlaps (see logs/phaseA.md).
* TOL = 1 px slack in every comparison.
"""
import re

TOL = 1
TYPES = {
    # type: (arity, ordered, width range)
    "non_overlap": (2, False, (320, 1920)),
    "contained":   (2, True,  (320, 1920)),
    "in_viewport": (1, True,  (320, 1920)),
    "above":       (2, True,  (320, 1920)),
    "left_of":     (2, True,  (1024, 1920)),
    "same_row":    (2, False, (1024, 1920)),
    "equal_width": (2, False, (1024, 1920)),
}
ID_RE = re.compile(r"^[A-Za-z][A-Za-z0-9_-]*$")


def wrange(rel):
    return TYPES[rel["type"]][2]


def canonical(rel):
    """Canonical key used for matching: (page_id, type, elements-tuple)."""
    arity, ordered, _ = TYPES[rel["type"]]
    els = list(rel["elements"])
    if not ordered:
        els = sorted(els)
    return (rel.get("page_id"), rel["type"], tuple(els))


def validate(rel, known_ids=None):
    """Return a list of human-readable problems (empty = OK)."""
    errs = []
    t = rel.get("type")
    if t not in TYPES:
        return [f"unknown relation type {t!r}; allowed: {sorted(TYPES)}"]
    els = rel.get("elements")
    if not isinstance(els, list) or len(els) != TYPES[t][0]:
        return [f"{t} takes exactly {TYPES[t][0]} element id(s), got {els!r}"]
    for e in els:
        if not isinstance(e, str) or not ID_RE.match(e):
            errs.append(f"invalid element id {e!r}")
        elif known_ids is not None and e not in known_ids:
            errs.append(f"element id {e!r} does not exist in the page")
    if len(els) == 2 and els[0] == els[1]:
        errs.append(f"{t} needs two different elements, got {els!r}")
    return errs


def _body(t):
    T = TOL
    if t == "non_overlap":
        return (f"(or (<= (right b1) (+ (left b2) {T})) (<= (right b2) (+ (left b1) {T})) "
                f"(<= (bottom b1) (+ (top b2) {T})) (<= (bottom b2) (+ (top b1) {T})))")
    if t == "contained":
        return (f"(and (>= (left b1) (- (left b2) {T})) (>= (top b1) (- (top b2) {T})) "
                f"(<= (right b1) (+ (right b2) {T})) (<= (bottom b1) (+ (bottom b2) {T})))")
    if t == "in_viewport":
        return f"(and (>= (left b1) (- 0 {T})) (<= (right b1) (+ (right root) {T})))"
    if t == "above":
        return f"(<= (bottom b1) (+ (top b2) {T}))"
    if t == "left_of":
        return f"(<= (right b1) (+ (left b2) {T}))"
    if t == "same_row":
        return f"(and (< (top b1) (- (bottom b2) {T})) (< (top b2) (- (bottom b1) {T})))"
    if t == "equal_width":
        return f"(and (<= (- (width b1) (width b2)) {T}) (<= (- (width b2) (width b1)) {T}))"
    raise ValueError(t)


def compile(rel, test_name="t"):
    """Return (test_name, vizassert_text) for one relation."""
    problems = validate(rel)
    if problems:
        raise ValueError("; ".join(problems))
    t, els = rel["type"], rel["elements"]
    if len(els) == 1:
        text = (f"(define-test ({test_name} b1)\n"
                f"  (=> (matches b1 (id {els[0]}))\n      {_body(t)}))\n")
    else:
        text = (f"(define-test ({test_name} b1 b2)\n"
                f"  (=> (matches b1 (id {els[0]})) (matches b2 (id {els[1]}))\n      {_body(t)}))\n")
    return test_name, text


if __name__ == "__main__":
    import json, sys
    for r in json.load(open(sys.argv[1])):
        print(";;", r.get("id"), r["type"], r["elements"], "range", wrange(r))
        print(compile(r)[1])
