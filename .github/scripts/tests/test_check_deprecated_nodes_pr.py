#!/usr/bin/env python3
"""Network-free tests for check_deprecated_nodes_pr.py.

Table-driven, no pytest, same harness as the sibling script tests.

Run: python3 .github/scripts/tests/test_check_deprecated_nodes_pr.py
"""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRIPT = HERE.parent / "check_deprecated_nodes_pr.py"
REPO_ROOT = HERE.parents[2]

spec = importlib.util.spec_from_file_location("cdn", SCRIPT)
cdn = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cdn)

DEP = ["| Line | 1 |", "| Old Thing | 1.2 |"]
REM = ["| Automizy | 2.0 | 1 |", "| iCalendar | 3.0 | 1 |"]
VER = [
    "| AI Agent | 3.1 | 1, 2, 3 |",
    "| Merge | 3.3 | 1, 2, 2.1, 3, 3.1, 3.2 |",
    "| Postgres | 2.9 | 1, 2, 2.8 |",
    "| Wait | 1.2 | 1, 1.1 |",
]


def page(dep=None, rem=None, ver=None, intro="n8n improves its node library over time."):
    dep = DEP if dep is None else dep
    rem = REM if rem is None else rem
    ver = VER if ver is None else ver
    return "\n".join([
        "---", "contentType: reference", "---", "",
        "# Deprecated and versioned nodes", "", intro, "",
        "## Deprecated nodes <a href=\"#deprecated-nodes\" id=\"deprecated-nodes\"></a>", "",
        "{% hint style=\"info\" %}", "Migrate them.", "{% endhint %}", "",
        "| Node | Final node version |", "|------|:-----------------:|", *dep, "",
        "## Removed nodes <a href=\"#removed-nodes\" id=\"removed-nodes\"></a>", "",
        "| Node | n8n version | Final node version |", "|------|:-----------:|:-----------------:|",
        *rem, "",
        "## Versioned nodes <a href=\"#versioned-nodes\" id=\"versioned-nodes\"></a>", "",
        "| Node | Current node version | Previous node versions |",
        "|------|:--------------------:|:-----------------------|", *ver, "",
    ])


def with_ver(i, line):
    v = list(VER)
    v[i] = line
    return v


def verdict(base, head):
    return cdn.evaluate(base, head)["verdict"]


BASE = page()
checks = []


def check(name, ok):
    checks.append((name, bool(ok)))


def main():
    # --- merge: safe edits only ---
    check("a Versioned version going up merges",
          verdict(BASE, page(ver=with_ver(3, "| Wait | 1.3 | 1, 1.1, 1.2 |"))) == "merge")
    check("1.10 is above 1.9",
          verdict(page(ver=with_ver(3, "| Wait | 1.9 | 1 |")),
                  page(ver=with_ver(3, "| Wait | 1.10 | 1, 1.9 |"))) == "merge")
    check("a Deprecated version going up merges",
          verdict(BASE, page(dep=["| Line | 1 |", "| Old Thing | 1.3 |"])) == "merge")
    added = VER[:2] + ["| Nextcloud | 1.1 | 1 |"] + VER[2:]
    check("a new Versioned row between Merge and Postgres merges",
          verdict(BASE, page(ver=added)) == "merge")
    check("a new first Versioned row merges",
          verdict(BASE, page(ver=["| Acuity Scheduling | 2.1 | 1, 2 |"] + VER)) == "merge")
    check("a new last Versioned row merges",
          verdict(BASE, page(ver=VER + ["| Zoom | 1.1 | 1 |"])) == "merge")
    check("case-insensitive order: n8n Form after Merge",
          verdict(BASE, page(ver=VER[:2] + ["| n8n Form | 2.6 | 1, 2.5 |"] + VER[2:])) == "merge")
    check("a version up and a new row together merge",
          verdict(BASE, page(ver=VER[:2] + ["| Nextcloud | 1.1 | 1 |", VER[2], "| Wait | 1.3 | 1, 1.1, 1.2 |"])) == "merge")

    # --- escalate: risky or broken ---
    check("identical page escalates", verdict(BASE, BASE) == "escalate")
    check("a Versioned version going down escalates",
          verdict(BASE, page(ver=with_ver(3, "| Wait | 1.1 | 1 |"))) == "escalate")
    check("a Deprecated version going down escalates",
          verdict(BASE, page(dep=["| Line | 1 |", "| Old Thing | 1.1 |"])) == "escalate")
    check("a new Deprecated row escalates",
          verdict(BASE, page(dep=DEP + ["| New Old | 1 |"])) == "escalate")
    check("a removed Deprecated row escalates",
          verdict(BASE, page(dep=DEP[:1])) == "escalate")
    check("a new Removed row escalates",
          verdict(BASE, page(rem=REM + ["| Spreadsheet File | 3.6 | 2 |"])) == "escalate")
    check("a removed Versioned row escalates",
          verdict(BASE, page(ver=VER[:3])) == "escalate")
    check("reordered Versioned rows escalate",
          verdict(BASE, page(ver=[VER[1], VER[0]] + VER[2:])) == "escalate")
    check("a renamed Versioned row escalates",
          verdict(BASE, page(ver=with_ver(3, "| Wait node | 1.2 | 1, 1.1 |"))) == "escalate")
    check("a renamed Deprecated row escalates",
          verdict(BASE, page(dep=["| Line | 1 |", "| Older Thing | 1.2 |"])) == "escalate")
    check("text changed outside the tables escalates",
          verdict(BASE, page(intro="Something else.", ver=with_ver(3, "| Wait | 1.3 | 1, 1.1, 1.2 |"))) == "escalate")
    check("a duplicate Versioned name escalates",
          verdict(BASE, page(ver=VER + ["| Wait | 1.2 | 1, 1.1 |"])) == "escalate")
    check("a new Versioned row already in the Deprecated table escalates",
          verdict(BASE, page(ver=VER[:2] + ["| Old Thing | 1.2 | 1 |"] + VER[2:])) == "escalate")
    check("a new Versioned row out of order escalates",
          verdict(BASE, page(ver=["| Zoom | 1.1 | 1 |"] + VER)) == "escalate")
    check("a new Versioned row without previous versions escalates",
          verdict(BASE, page(ver=VER[:2] + ["| Nextcloud | 1.1 |  |"] + VER[2:])) == "escalate")
    check("a previous version not below current escalates",
          verdict(BASE, page(ver=with_ver(3, "| Wait | 1.3 | 1, 1.1, 1.2, 1.4 |"))) == "escalate")
    check("dropping a previous version escalates",
          verdict(BASE, page(ver=with_ver(3, "| Wait | 1.3 | 1.1, 1.2 |"))) == "escalate")
    check("not adding the old current version escalates",
          verdict(BASE, page(ver=with_ver(3, "| Wait | 1.3 | 1, 1.1 |"))) == "escalate")
    check("a version that is not a number escalates",
          verdict(BASE, page(ver=with_ver(3, "| Wait | 1.3a | 1, 1.1, 1.2 |"))) == "escalate")
    check("a malformed row escalates",
          verdict(BASE, page(ver=with_ver(3, "| Wait | 1.3 |"))) == "escalate")
    check("a missing table escalates",
          verdict(BASE, BASE.replace("## Removed nodes", "## Gone nodes")) == "escalate")
    check("a changed column alignment escalates",
          verdict(BASE, BASE.replace("|:-----------------------|", "|:----------------------:|")) == "escalate")
    many = [f"| Node {i:03d} | 1.1 | 1 |" for i in range(20)]
    check("more than 15 new rows escalates",
          verdict(page(ver=[]), page(ver=many)) == "escalate")
    base_many = page(ver=[f"| Node {i:03d} | 1.1 | 1 |" for i in range(90)])
    head_many = page(ver=[f"| Node {i:03d} | 1.2 | 1, 1.1 |" for i in range(90)])
    check("more than 80 changed rows escalates", verdict(base_many, head_many) == "escalate")
    check("exactly 15 new rows merges",
          verdict(page(ver=[]), page(ver=many[:15])) == "merge")
    base_80 = page(ver=[f"| Node {i:03d} | 1.1 | 1 |" for i in range(80)])
    head_80 = page(ver=[f"| Node {i:03d} | 1.2 | 1, 1.1 |" for i in range(80)])
    check("exactly 80 changed rows merges", verdict(base_80, head_80) == "merge")

    # --- previous versions of an existing row: only appended after a version up ---
    rewrite = cdn.evaluate(BASE, page(ver=with_ver(3, "| Wait | 1.2 | 0.5, 1, 1.1 |")))
    check("a new previous version without a version up escalates for that reason",
          rewrite["verdict"] == "escalate"
          and "without a new current version" in rewrite["reason"])
    check("reordered previous versions with a version up escalate",
          verdict(BASE, page(ver=with_ver(3, "| Wait | 1.3 | 1.1, 1, 1.2 |"))) == "escalate")
    check("reordered previous versions escalate",
          verdict(BASE, page(ver=with_ver(3, "| Wait | 1.2 | 1.1, 1 |"))) == "escalate")
    check("a repeated previous version escalates",
          verdict(BASE, page(ver=with_ver(3, "| Wait | 1.2 | 1, 1, 1.1 |"))) == "escalate")
    check("a made-up old previous version slipped in with a version up escalates",
          verdict(BASE, page(ver=with_ver(3, "| Wait | 1.3 | 0.5, 1, 1.1, 1.2 |"))) == "escalate")
    check("a version up that adds every version in between merges",
          verdict(BASE, page(ver=with_ver(3, "| Wait | 1.4 | 1, 1.1, 1.2, 1.3 |"))) == "merge")

    # --- names compare case-insensitively ---
    check("a case-only duplicate of a Versioned row escalates",
          verdict(BASE, page(ver=VER[:1] + ["| ai agent | 3.1 | 1, 2, 3 |"] + VER[1:])) == "escalate")
    check("a case-only rename of a Versioned row escalates",
          verdict(BASE, page(ver=with_ver(0, "| ai agent | 3.1 | 1, 2, 3 |"))) == "escalate")
    two_new = cdn.evaluate(BASE, page(ver=VER[:2] + ["| Nextcloud | 1.1 | 1 |",
                                                     "| nextcloud | 1.1 | 1 |"] + VER[2:]))
    check("two new rows that differ only in case escalate as a duplicate",
          two_new["verdict"] == "escalate" and "appears twice" in two_new["reason"])

    # --- a huge version escalates instead of raising ---
    huge = "9" * 5000
    try:
        huge_verdict = verdict(BASE, page(ver=with_ver(3, f"| Wait | {huge} | 1, 1.1, 1.2 |")))
    except Exception:  # noqa: BLE001 - any raise is the failure this test is for
        huge_verdict = "raised"
    check("a 5000-digit version escalates without raising", huge_verdict == "escalate")

    # --- the live page in this repo parses cleanly ---
    live = (REPO_ROOT / "docs/integrations/builtin/deprecated-nodes.md").read_text(encoding="utf-8")
    parsed, err = cdn.find_tables(live)
    check("the live deprecated-nodes.md parses", err is None)
    check("the live page has rows in all three tables",
          parsed is not None and all(len(t["rows"]) > 0 for t in parsed["tables"].values()))


if __name__ == "__main__":
    main()
    failed = [n for n, ok in checks if not ok]
    for n, ok in checks:
        print(("PASS" if ok else "FAIL"), "-", n)
    print("=" * 70)
    print(f"{len(checks) - len(failed)}/{len(checks)} passed")
    raise SystemExit(1 if failed else 0)
