#!/usr/bin/env python3
"""Decide what to do with an automated deprecated-nodes PR.

The DocOps "Deprecated Nodes Review" flow (n8n P8VxaYkZx1pgXIli) compares
docs/integrations/builtin/deprecated-nodes.md with the node list of the current
stable n8n release, read from its Docker image. It splits the edits in two:

- safe edits go into a PR with the marker <!-- docops:automation=deprecated-nodes -->:
  a node version that goes up, and a new row in the Versioned table;
- risky edits (a new Deprecated or Removed row, a version that goes down, a rename)
  go to a person in Slack and never reach a marked PR.

This verdict is the second line of that split. It proves that the PR head differs
from its base ONLY by safe edits. Anything else escalates, so a bug in the flow can
never auto-merge a lost row, a lowered version or a new deprecation.

Rules (every one must hold for `merge`):
  * every line outside the three table bodies is byte-identical (prose, hints,
    headings, frontmatter, the header and separator rows of each table);
  * the Removed table body is byte-identical;
  * Deprecated: same rows in the same order, same names; only the version cell may
    change, and only upwards;
  * Versioned: every base row is kept, in the same relative order, with the same
    name. A changed row must have a higher current version; any other change to a
    row escalates. The previous versions are the old list unchanged, in the same
    order, followed only by new values: the old current version must be one of them,
    none is below the old current version, none appears twice, and every previous
    version is lower than the new current one;
  * a new Versioned row has 3 cells, a name found in no base table and only once in
    the head (both case-insensitive, so a case-only copy or rename escalates),
    at least one previous version, a current version above every previous one, and
    sits at its alphabetical place (case-insensitive, like the flow);
  * every version is a number like 2 or 1.10 (at most 6 digits per part), compared
    part by part;
  * at most 80 changed rows and 15 new rows;
  * raw text of an unchanged cell stays byte-identical (alignment is kept).

Verdicts:
  merge     only safe edits, as above
  escalate  anything else

Usage:
    check_deprecated_nodes_pr.py --base FILE --head FILE

Stdlib only, no network. Mirrors .github/scripts/check_reusable_index_pr.py.
"""

import argparse
import json
import re
import sys

SECTIONS = (
    ("deprecated", "## Deprecated nodes", 2),
    ("removed", "## Removed nodes", 3),
    ("versioned", "## Versioned nodes", 3),
)
# Bounded digits, so int() in vkey can never hit Python's digit limit and raise.
VERSION_RE = re.compile(r"^[0-9]{1,6}(\.[0-9]{1,6})?$")
SEPARATOR_CELL_RE = re.compile(r"^:?-{3,}:?$")
MAX_CHANGED_ROWS = 80
MAX_ADDED_ROWS = 15


def vkey(token):
    return tuple(int(p) for p in token.split("."))


def vcmp(a, b):
    """Compare two version tokens part by part (1.10 > 1.9), padding with zeros."""
    ka, kb = vkey(a), vkey(b)
    n = max(len(ka), len(kb))
    ka += (0,) * (n - len(ka))
    kb += (0,) * (n - len(kb))
    return (ka > kb) - (ka < kb)


def segments(line):
    """Raw text between pipes, without the outer empty pieces. Keeps padding."""
    body = line.rstrip("\n")
    if not body.startswith("|") or not body.rstrip().endswith("|"):
        return None
    return body.rstrip()[1:-1].split("|")


def find_tables(text):
    """Locate the three tables. Returns ({name: table}, error)."""
    lines = text.split("\n")
    tables = {}
    for name, heading, ncols in SECTIONS:
        h = next((i for i, l in enumerate(lines) if l.startswith(heading)), None)
        if h is None:
            return None, f"heading '{heading}' not found"
        t = next((i for i in range(h + 1, len(lines)) if lines[i].startswith("|")), None)
        if t is None or t + 1 >= len(lines):
            return None, f"no table under '{heading}'"
        header = segments(lines[t])
        sep = segments(lines[t + 1])
        if header is None or sep is None or len(header) != ncols or len(sep) != ncols:
            return None, f"table under '{heading}' does not have {ncols} columns"
        if not all(SEPARATOR_CELL_RE.match(c.strip()) for c in sep):
            return None, f"table under '{heading}' has no separator row"
        first = t + 2
        last = first
        while last < len(lines) and lines[last].startswith("|"):
            last += 1
        rows = []
        for i in range(first, last):
            seg = segments(lines[i])
            if seg is None or len(seg) != ncols:
                return None, f"malformed row in '{heading}': {lines[i][:80]}"
            cells = [c.strip() for c in seg]
            if not cells[0]:
                return None, f"row without a name in '{heading}'"
            rows.append({"line": lines[i], "seg": seg, "cells": cells})
        tables[name] = {"first": first, "last": last, "rows": rows}
    spans = sorted((t["first"], t["last"]) for t in tables.values())
    for (a0, a1), (b0, _b1) in zip(spans, spans[1:]):
        if a1 > b0:
            return None, "tables overlap"
    return {"lines": lines, "tables": tables}, None


def outside(parsed):
    """Every line that is not a table body row, with a placeholder per body."""
    out = []
    lines = parsed["lines"]
    bodies = sorted(((t["first"], t["last"], n) for n, t in parsed["tables"].items()))
    i = 0
    for first, last, name in bodies:
        out.extend(lines[i:first])
        out.append(f"<{name} body>")
        i = last
    out.extend(lines[i:])
    return out


def bad_version(token):
    return not VERSION_RE.match(token)


def prev_list(cell):
    return [p.strip() for p in cell.split(",") if p.strip()] if cell.strip() else []


def check_deprecated(base_rows, head_rows):
    if len(base_rows) != len(head_rows):
        return None, (f"the Deprecated table went from {len(base_rows)} to "
                      f"{len(head_rows)} rows; rows are only added or removed by a person")
    changed = 0
    for b, h in zip(base_rows, head_rows):
        if b["line"] == h["line"]:
            continue
        if b["seg"][0] != h["seg"][0]:
            return None, f"a Deprecated row was renamed or moved: '{b['cells'][0]}'"
        old, new = b["cells"][1], h["cells"][1]
        if bad_version(old) or bad_version(new):
            return None, f"Deprecated row '{b['cells'][0]}' has a version that is not a number"
        if vcmp(new, old) <= 0:
            return None, f"Deprecated row '{b['cells'][0]}' version goes from {old} to {new}"
        changed += 1
    return changed, None


def check_versioned(base_rows, head_rows, known_names):
    base_by = {}
    for r in base_rows:
        base_by.setdefault(r["cells"][0], r)
    head_names = [r["cells"][0] for r in head_rows]
    head_lower = [n.lower() for n in head_names]
    dupe = next((head_names[i] for i, n in enumerate(head_lower) if head_lower.count(n) > 1),
                None)
    if dupe:
        return None, None, f"'{dupe}' appears twice in the Versioned table (case-insensitive)"
    # Every base row kept, same relative order.
    kept = [n for n in head_names if n in base_by]
    if kept != [r["cells"][0] for r in base_rows]:
        missing = [r["cells"][0] for r in base_rows if r["cells"][0] not in head_names]
        if missing:
            return None, None, (f"{len(missing)} Versioned row(s) removed or renamed, "
                                f"for example '{missing[0]}'")
        return None, None, "Versioned rows changed order"
    changed = 0
    added = 0
    for idx, h in enumerate(head_rows):
        name, cur, prev_cell = h["cells"]
        if bad_version(cur):
            return None, None, f"Versioned row '{name}' current version '{cur}' is not a number"
        prevs = prev_list(prev_cell)
        if any(bad_version(p) for p in prevs):
            return None, None, f"Versioned row '{name}' has a previous version that is not a number"
        if any(vcmp(p, cur) >= 0 for p in prevs):
            return None, None, f"Versioned row '{name}' lists a previous version not below {cur}"
        b = base_by.get(name)
        if b is None:
            # A new row.
            if name.lower() in known_names:
                return None, None, f"new Versioned row '{name}' is already in another table"
            if not prevs:
                return None, None, f"new Versioned row '{name}' has no previous version"
            low = name.lower()
            if idx > 0 and head_rows[idx - 1]["cells"][0].lower() >= low:
                return None, None, f"new Versioned row '{name}' is not at its alphabetical place"
            if idx + 1 < len(head_rows) and head_rows[idx + 1]["cells"][0].lower() <= low:
                return None, None, f"new Versioned row '{name}' is not at its alphabetical place"
            added += 1
            continue
        if b["line"] == h["line"]:
            continue
        if b["seg"][0] != h["seg"][0]:
            return None, None, f"Versioned row '{name}' name cell changed"
        old_cur, old_prev_cell = b["cells"][1], b["cells"][2]
        if bad_version(old_cur):
            return None, None, f"Versioned row '{name}' on main has a version that is not a number"
        c = vcmp(cur, old_cur)
        if c < 0:
            return None, None, f"Versioned row '{name}' version goes down from {old_cur} to {cur}"
        if c == 0:
            # The line differs but the current version doesn't go up: a history rewrite,
            # a reorder or a cell edit. Only a person may make it.
            return None, None, (f"Versioned row '{name}' changed without a new current "
                                f"version")
        old_prevs = prev_list(old_prev_cell)
        if any(bad_version(p) for p in old_prevs):
            return None, None, (f"Versioned row '{name}' on main has a previous version "
                                f"that is not a number")
        if prevs[:len(old_prevs)] != old_prevs:
            return None, None, (f"Versioned row '{name}' changes its previous versions; "
                                f"the old list must stay as is, in the same order")
        new_prevs = prevs[len(old_prevs):]
        if old_cur not in new_prevs:
            return None, None, (f"Versioned row '{name}' drops previous version(s) "
                                f"{old_cur}")
        if len(set(prevs)) != len(prevs):
            return None, None, f"Versioned row '{name}' lists a previous version twice"
        if any(vcmp(p, old_cur) < 0 for p in new_prevs):
            return None, None, (f"Versioned row '{name}' adds a previous version below "
                                f"its old current version {old_cur}")
        changed += 1
    return changed, added, None


def evaluate(base_text, head_text):
    """Decide the verdict for a deprecated-nodes PR. Pure, no I/O."""
    out = {"verdict": "escalate", "reason": "", "base": {}, "head": {}}
    head, err = find_tables(head_text)
    if err:
        out["reason"] = f"proposed deprecated-nodes.md is not well formed: {err}"
        return out
    base, base_err = find_tables(base_text)
    if base_err:
        out["reason"] = f"could not parse deprecated-nodes.md on main: {base_err}"
        return out
    for side, parsed in (("base", base), ("head", head)):
        out[side] = {n: len(t["rows"]) for n, t in parsed["tables"].items()}

    if base_text == head_text:
        out["reason"] = "proposed page is identical to main"
        return out
    if outside(base) != outside(head):
        out["reason"] = "text outside the three table bodies changed"
        return out
    bt, ht = base["tables"], head["tables"]
    if [r["line"] for r in bt["removed"]["rows"]] != [r["line"] for r in ht["removed"]["rows"]]:
        out["reason"] = "the Removed table changed; Removed rows are added by a person"
        return out
    for r in ht["removed"]["rows"] + ht["deprecated"]["rows"]:
        if r["cells"][-1] and bad_version(r["cells"][-1]):
            out["reason"] = f"row '{r['cells'][0]}' has a version that is not a number"
            return out

    dep_changed, reason = check_deprecated(bt["deprecated"]["rows"], ht["deprecated"]["rows"])
    if reason:
        out["reason"] = reason
        return out
    # A new Versioned row must not be a node the other tables already list. (A base
    # Versioned name cannot come back as "new": it would be matched as kept.)
    known_other = {r["cells"][0].lower() for n in ("deprecated", "removed") for r in bt[n]["rows"]}
    ver_changed, ver_added, reason = check_versioned(
        bt["versioned"]["rows"], ht["versioned"]["rows"], known_other)
    if reason:
        out["reason"] = reason
        return out
    total = dep_changed + ver_changed
    if total > MAX_CHANGED_ROWS:
        out["reason"] = f"{total} changed rows is more than the cap of {MAX_CHANGED_ROWS}"
        return out
    if ver_added > MAX_ADDED_ROWS:
        out["reason"] = f"{ver_added} new rows is more than the cap of {MAX_ADDED_ROWS}"
        return out

    out["verdict"] = "merge"
    out["reason"] = (f"safe edits only: {dep_changed} Deprecated version(s) up, "
                     f"{ver_changed} Versioned row(s) up, {ver_added} new Versioned row(s)")
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description="Decide a deprecated-nodes PR verdict.")
    ap.add_argument("--base", required=True, help="path to deprecated-nodes.md on the PR base")
    ap.add_argument("--head", required=True, help="path to deprecated-nodes.md on the PR head")
    args = ap.parse_args()
    try:
        base_text = open(args.base, encoding="utf-8").read()
        head_text = open(args.head, encoding="utf-8").read()
    except OSError as e:
        sys.stderr.write(f"cannot read deprecated-nodes file: {e}\n")
        return 2
    print(json.dumps(evaluate(base_text, head_text)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
