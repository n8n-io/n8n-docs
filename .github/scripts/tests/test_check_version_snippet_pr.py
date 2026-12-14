#!/usr/bin/env python3
"""Network-free, table-driven tests for check_version_snippet_pr.py.

Covers every verdict row plus single-tag bump, head between base and registry,
head == base, and the structural failures (extra line, missing line, malformed
semver, unrelated prose edited). Also covers registry_versions(), which maps the
Docker Hub `stable` / `beta` tags to X.Y.Z by amd64 digest, against a real
2026-12-03 snapshot of the tag list (fixtures/docker_hub/).

Run: python3 .github/scripts/tests/test_check_version_snippet_pr.py
"""
import copy
import importlib.util
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRIPT = HERE.parent / "check_version_snippet_pr.py"

spec = importlib.util.spec_from_file_location("cvs", SCRIPT)
cvs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cvs)

DOCKER_HUB = json.loads(
    (HERE / "fixtures" / "docker_hub" / "tags-2026-12-03.json").read_text("utf-8"))


def snippet(stable: str, beta: str, extra: str = "", prose: str = "production use") -> str:
    """The real file shape (see the include), parametrized on the two numbers.
    `extra` injects a duplicate line; `prose` lets a test edit unrelated text."""
    return (
        "---\n"
        "title: latest-next-version\n"
        "---\n"
        "{% hint style=\"info\" %}\n"
        "**Stable and Beta versions**\n"
        "\n"
        f"n8n releases a new minor version most weeks. The `stable` version is for {prose}.\n"
        "\n"
        f"Current `stable`: {stable}\n"
        f"Current `beta`: {beta}\n"
        f"{extra}"
        "{% endhint %}\n"
    )


checks = []


def check(name, cond):
    checks.append((name, bool(cond)))


def verdict(base_s, base_b, head_s, head_b, reg_s, reg_b, **kw):
    return cvs.evaluate(
        snippet(base_s, base_b, prose=kw.get("base_prose", "production use")),
        snippet(head_s, head_b, extra=kw.get("head_extra", ""), prose=kw.get("head_prose", "production use")),
        reg_s, reg_b,
    )["verdict"]


def tag(name, amd64_digest, arm64_digest="sha256:arm"):
    """A Docker Hub tag object in the shape the API returns (trimmed)."""
    return {"name": name, "images": [
        {"architecture": "amd64", "variant": None, "os": "linux", "digest": amd64_digest},
        {"architecture": "arm64", "variant": None, "os": "linux", "digest": arm64_digest},
    ]}


def main():
    # --- merge rows ---
    check("both tags bump, head == npm -> merge",
          verdict("2.36.7", "2.37.3", "2.36.8", "2.37.4", "2.36.8", "2.37.4") == "merge")
    check("single-tag bump (stable only) -> merge",
          verdict("2.36.7", "2.37.3", "2.36.8", "2.37.3", "2.36.8", "2.37.4") == "merge")
    check("head between base and registry (registry moved past) -> merge",
          verdict("2.36.7", "2.37.3", "2.36.8", "2.37.3", "2.36.9", "2.37.4") == "merge")

    # --- close_outdated rows ---
    check("head == base (improves nothing), base <= registry -> close_outdated",
          verdict("2.36.7", "2.37.3", "2.36.7", "2.37.3", "2.36.8", "2.37.4") == "close_outdated")
    check("head older than base -> close_outdated",
          verdict("2.36.8", "2.37.4", "2.36.7", "2.37.3", "2.36.8", "2.37.4") == "close_outdated")

    # --- escalate rows ---
    check("any head > registry -> escalate",
          verdict("2.36.7", "2.37.3", "2.36.9", "2.37.3", "2.36.8", "2.37.4") == "escalate")
    check("base > registry (docs ahead / rollback), head <= registry -> escalate",
          verdict("2.36.9", "2.37.3", "2.36.7", "2.37.3", "2.36.7", "2.37.3") == "escalate")
    check("mixed: stable improves, beta regresses below base -> escalate",
          verdict("2.36.7", "2.37.3", "2.36.8", "2.37.2", "2.36.9", "2.37.4") == "escalate")
    check("registry version malformed -> escalate",
          cvs.evaluate(snippet("2.36.7", "2.37.3"), snippet("2.36.8", "2.37.4"),
                       "2.36", "2.37.4")["verdict"] == "escalate")

    # --- structural failures -> escalate ---
    check("extra duplicate stable line -> escalate",
          verdict("2.36.7", "2.37.3", "2.36.8", "2.37.4", "2.36.8", "2.37.4",
                  head_extra="Current `stable`: 2.36.8\n") == "escalate")
    check("malformed head semver -> escalate",
          cvs.evaluate(snippet("2.36.7", "2.37.3"), snippet("2.36", "2.37.4"),
                       "2.36.8", "2.37.4")["verdict"] == "escalate")
    check("unrelated prose edited -> escalate",
          verdict("2.36.7", "2.37.3", "2.36.8", "2.37.4", "2.36.8", "2.37.4",
                  head_prose="something else entirely") == "escalate")

    # whitespace changed on a version line (not just the number) -> escalate
    head_ws = snippet("2.36.8", "2.37.4").replace("Current `stable`: 2.36.8", "Current `stable`:  2.36.8")
    check("extra whitespace on the stable line -> escalate",
          cvs.evaluate(snippet("2.36.7", "2.37.3"), head_ws, "2.36.8", "2.37.4")["verdict"] == "escalate")

    # non-canonical semver (leading zero) -> escalate
    check("leading-zero head semver -> escalate",
          cvs.evaluate(snippet("2.36.7", "2.37.3"), snippet("2.36.08", "2.37.4"),
                       "2.36.8", "2.37.4")["verdict"] == "escalate")

    # missing beta line -> escalate (build a head with the beta line removed)
    head_no_beta = snippet("2.36.8", "2.37.4").replace("Current `beta`: 2.37.4\n", "")
    check("missing beta line -> escalate",
          cvs.evaluate(snippet("2.36.7", "2.37.3"), head_no_beta, "2.36.8", "2.37.4")["verdict"] == "escalate")

    # --- reason plumbing sanity ---
    r = cvs.evaluate(snippet("2.36.7", "2.37.3"), snippet("2.36.8", "2.37.4"), "2.36.8", "2.37.4")
    check("merge verdict carries base/head/registry", r["base"]["stable"] == "2.36.7"
          and r["head"]["stable"] == "2.36.8" and r["registry"]["beta"] == "2.37.4")
    check("verdict no longer reports an npm key", "npm" not in r)

    # --- registry_versions: Docker Hub stable/beta -> X.Y.Z by amd64 digest ---
    # The snapshot is one page of the full tag list. Split it the way the
    # orchestrator fetches it: the two alias tags, and the version tags (names
    # with a dot).
    results = DOCKER_HUB["results"]
    stable = next(t for t in results if t["name"] == "stable")
    beta = next(t for t in results if t["name"] == "beta")
    versions = [t for t in results if "." in t["name"]]
    check("real snapshot: stable -> 3.4.3, beta -> 3.5.2",
          cvs.registry_versions(stable, beta, versions) == ("3.4.3", "3.5.2", None))
    # The snapshot also holds 3.4.3-amd64, 3.4.3-b066ffa and `latest` with the same
    # amd64 digest as `stable`; only the plain X.Y.Z tag counts.
    check("suffixed tags with the same digest are ignored",
          any(t["name"] == "3.4.3-amd64" for t in versions)
          and cvs.alias_versions(stable, versions) == ["3.4.3"])

    two = copy.deepcopy(versions) + [tag("3.4.4", cvs._amd64_digest(stable))]
    s, b, err = cvs.registry_versions(stable, beta, two)
    check("stable maps to two versions -> no version, error",
          s is None and b is None and "3.4.3, 3.4.4" in (err or ""))

    s, b, err = cvs.registry_versions(stable, None, versions)
    check("missing beta tag -> no version, error",
          s is None and b is None and "`beta` not found" in (err or ""))

    no_match = [t for t in versions if t["name"] != "3.5.2"]
    s, b, err = cvs.registry_versions(stable, beta, no_match)
    check("beta digest matches no X.Y.Z tag -> no version, error",
          s is None and b is None and "found: none" in (err or ""))

    arm_only = {"name": "stable", "images": [{"architecture": "arm64", "os": "linux",
                                              "digest": "sha256:x"}]}
    s, b, err = cvs.registry_versions(arm_only, beta, versions)
    check("stable without an amd64 image -> no version, error",
          s is None and "amd64" in (err or ""))
    check("alias without an amd64 image maps to nothing",
          cvs.alias_versions(arm_only, versions) == [])

    check("empty version list -> no version, error",
          cvs.registry_versions(stable, beta, [])[2] is not None)
    check("synthetic stable/beta resolve",
          cvs.registry_versions(tag("stable", "sha256:a"), tag("beta", "sha256:b"),
                                [tag("3.4.3", "sha256:a"), tag("3.5.2", "sha256:b"),
                                 tag("3.4.3-debian", "sha256:a")])
          == ("3.4.3", "3.5.2", None))

if __name__ == "__main__":
    main()
    failed = [n for n, ok in checks if not ok]
    for n, ok in checks:
        print(("PASS" if ok else "FAIL"), "-", n)
    print("=" * 70)
    print(f"{len(checks) - len(failed)}/{len(checks)} passed")
    raise SystemExit(1 if failed else 0)
