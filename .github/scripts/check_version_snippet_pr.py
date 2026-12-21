#!/usr/bin/env python3
"""Decide what to do with an automated version-snippet PR.

The DocOps version-snippet automation opens PRs that change only the two semver
strings in
docs/reusable-content/.gitbook/includes/self-hosting/installation/latest-next-version.md:

    Current `stable`: 3.4.3
    Current `beta`: 3.5.2

This script compares, per tag (stable and beta independently):
  base = the version on main (the GitBook Git Sync source, so authoritative)
  head     = the version the PR proposes
  registry = the version the n8nio/n8n Docker Hub `stable` / `beta` tag points at
and prints a JSON verdict the auto-merge workflow branches on. It never merges or
closes anything itself; it only decides. It always exits 0 (the workflow reads
the JSON); a usage error exits 2.

Verdicts (see .github/workflows/docops-auto-merge.yml):
  merge          both tags base <= head <= registry, and at least one head > base
  close_outdated both tags head <= base, and base <= registry (PR improves nothing)
  escalate       structural check fails, OR any head > registry, OR any
                 base > registry, OR one tag improves while the other regresses
                 below base

checks_failed / checks_timeout are decided by the workflow from CI, not here.

Why Docker Hub and not npm: since n8n 3.x became the stable line (3 Dec 2026), n8n
ships as a Docker image only, with no npm package, so npm dist-tags no longer say
what `stable` and `beta` are (DOC-2724). Docker Hub tags carry no version in the
`stable` / `beta` names, so registry_versions() maps each one to the single plain
X.Y.Z tag whose linux/amd64 image has the same digest. It is pure: the orchestrator
fetches the two alias tags and the version tags and passes them in.

Usage:
    check_version_snippet_pr.py --base FILE --head FILE \
        --registry-stable X --registry-beta Y

Stdlib only, no network. Mirrors .github/scripts/check_internal_links.py /
gitbook_preview_links.py conventions.
"""

import argparse
import json
import re
import sys

# Three groups: prefix (kept), value (blanked for the structural compare),
# trailing whitespace (kept). Keeping prefix + trailing exact means ANY change
# beyond the number itself - including whitespace on these lines - is detected.
STABLE_RE = re.compile(r"^(Current `stable`:[ \t]+)(.+?)([ \t]*)$", re.MULTILINE)
BETA_RE = re.compile(r"^(Current `beta`:[ \t]+)(.+?)([ \t]*)$", re.MULTILINE)
# ASCII-only, no leading zeros: a plain canonical X.Y.Z. `[0-9]` (not `\d`)
# excludes Unicode digits.
SEMVER_RE = re.compile(r"\A(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)\Z")


def _semver(v: str):
    """('2.36.7') -> (2, 36, 7). None if not a plain canonical X.Y.Z."""
    if not SEMVER_RE.match(v or ""):
        return None
    try:
        return tuple(int(p) for p in v.split("."))
    except ValueError:  # pathologically large component
        return None


def _parse_one(text: str, regex: re.Pattern, tag: str):
    """Return (value, error). Requires exactly one occurrence with a valid
    plain semver; otherwise (None, reason)."""
    matches = list(regex.finditer(text or ""))
    if len(matches) == 0:
        return None, f"no `{tag}` version line found"
    if len(matches) > 1:
        return None, f"expected exactly one `{tag}` line, found {len(matches)}"
    val = matches[0].group(2)
    if _semver(val) is None:
        return None, f"`{tag}` value {val!r} is not a plain X.Y.Z semver"
    return val, None


def _blanked(text: str) -> str:
    """The file with only the two version *values* replaced by a sentinel,
    preserving all surrounding bytes, so two files that differ ONLY in the two
    numbers compare identical - and any other change (prose, spacing) does not.
    Deliberately avoids holding a second copy of the template (nothing to drift)."""
    text = STABLE_RE.sub(r"\1<VER>\3", text)
    text = BETA_RE.sub(r"\1<VER>\3", text)
    return text


def _structural(base_text: str, head_text: str):
    """Return (ok, reason, parsed) where parsed = {bs,bb,hs,hb} on success."""
    bs, e = _parse_one(base_text, STABLE_RE, "stable")
    if e:
        return False, f"base file: {e}", None
    bb, e = _parse_one(base_text, BETA_RE, "beta")
    if e:
        return False, f"base file: {e}", None
    hs, e = _parse_one(head_text, STABLE_RE, "stable")
    if e:
        return False, f"head file: {e}", None
    hb, e = _parse_one(head_text, BETA_RE, "beta")
    if e:
        return False, f"head file: {e}", None
    if _blanked(base_text) != _blanked(head_text):
        return False, "the PR changes more than the two version numbers", None
    return True, None, {"bs": bs, "bb": bb, "hs": hs, "hb": hb}


def _amd64_digest(tag: dict):
    """The linux/amd64 image digest of a Docker Hub tag object, or None."""
    for img in tag.get("images") or []:
        if img.get("architecture") == "amd64" and img.get("os") == "linux":
            return img.get("digest") or None
    return None


def alias_versions(alias_tag, version_tags: list) -> list:
    """The plain X.Y.Z tag names in `version_tags` whose linux/amd64 digest equals
    the one of `alias_tag`, sorted. Empty if the alias has no amd64 image.

    Suffixed tags (3.4.3-debian, 3.4.3-amd64, ...) share the digest but are not
    plain X.Y.Z, so they never count.
    """
    digest = _amd64_digest(alias_tag) if isinstance(alias_tag, dict) else None
    if not digest:
        return []
    names = {t["name"] for t in version_tags or []
             if isinstance(t, dict) and _semver(t.get("name"))
             and _amd64_digest(t) == digest}
    return sorted(names, key=_semver)


def registry_versions(stable_tag, beta_tag, version_tags: list):
    """Map the Docker Hub `stable` and `beta` tags to plain X.Y.Z versions.

    `stable_tag` / `beta_tag` are the tag objects from
    https://hub.docker.com/v2/repositories/n8nio/n8n/tags/<alias> (None if the tag
    does not exist). `version_tags` are the tag objects collected from the paged
    https://hub.docker.com/v2/repositories/n8nio/n8n/tags?name=.&ordering=last_updated
    list. Each alias must resolve to exactly one plain X.Y.Z tag with the same
    linux/amd64 digest. Returns (stable, beta, error); on any doubt (tag missing, no
    amd64 image, zero or several matching versions) stable and beta are None and
    error says why, so the caller fails closed.
    """
    found = {}
    for alias, tag in (("stable", stable_tag), ("beta", beta_tag)):
        if not isinstance(tag, dict):
            return None, None, f"Docker Hub tag `{alias}` not found"
        if not _amd64_digest(tag):
            return None, None, f"Docker Hub tag `{alias}` has no linux/amd64 image"
        versions = alias_versions(tag, version_tags)
        if len(versions) != 1:
            got = ", ".join(versions) if versions else "none"
            return None, None, (f"Docker Hub tag `{alias}` must map to exactly one "
                                f"X.Y.Z tag by amd64 digest, found: {got}")
        found[alias] = versions[0]
    return found["stable"], found["beta"], None


def evaluate(base_text: str, head_text: str, registry_stable: str,
             registry_beta: str) -> dict:
    """Pure verdict function. Returns {verdict, reason, base, head, registry}."""
    ns_ok, nb_ok = _semver(registry_stable), _semver(registry_beta)
    out = {
        "verdict": "escalate",
        "reason": "",
        "base": {"stable": None, "beta": None},
        "head": {"stable": None, "beta": None},
        "registry": {"stable": registry_stable, "beta": registry_beta},
    }

    if ns_ok is None or nb_ok is None:
        out["reason"] = "registry version is not a plain X.Y.Z semver (stable/beta)"
        return out

    ok, reason, p = _structural(base_text, head_text)
    if not ok:
        out["reason"] = f"structural: {reason}"
        return out

    bs, bb = _semver(p["bs"]), _semver(p["bb"])
    hs, hb = _semver(p["hs"]), _semver(p["hb"])
    ns, nb = ns_ok, nb_ok
    out["base"] = {"stable": p["bs"], "beta": p["bb"]}
    out["head"] = {"stable": p["hs"], "beta": p["hb"]}

    # A wrong number reaching docs, or the registry moving backwards -> escalate.
    if hs > ns or hb > nb:
        out["reason"] = "head proposes a version Docker Hub does not publish (head > registry)"
        return out
    if bs > ns or bb > nb:
        out["reason"] = "docs are ahead of Docker Hub (base > registry) - possible rollback/retag"
        return out

    # One tag improves while the other regresses below base -> escalate.
    stable_improves, beta_improves = hs > bs, hb > bb
    stable_regresses, beta_regresses = hs < bs, hb < bb
    if (stable_improves and beta_regresses) or (beta_improves and stable_regresses):
        out["reason"] = "mixed change: one tag improves while the other regresses below base"
        return out

    # merge: both within [base, registry], at least one strictly improves.
    if bs <= hs <= ns and bb <= hb <= nb and (stable_improves or beta_improves):
        out["verdict"] = "merge"
        out["reason"] = "improves at least one tag toward Docker Hub; nothing regresses"
        return out

    # close_outdated: improves nothing and base is not ahead of the registry.
    if hs <= bs and hb <= bb and bs <= ns and bb <= nb:
        out["verdict"] = "close_outdated"
        out["reason"] = "PR improves nothing over what is already on main"
        return out

    out["reason"] = "no verdict rule matched"
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description="Decide a version-snippet PR verdict.")
    ap.add_argument("--base", required=True, help="path to the snippet file on main")
    ap.add_argument("--head", required=True, help="path to the snippet file on the PR head")
    ap.add_argument("--registry-stable", required=True,
                    help="version the Docker Hub `stable` tag points at")
    ap.add_argument("--registry-beta", required=True,
                    help="version the Docker Hub `beta` tag points at")
    args = ap.parse_args()

    try:
        base_text = open(args.base, encoding="utf-8").read()
        head_text = open(args.head, encoding="utf-8").read()
    except OSError as e:
        sys.stderr.write(f"cannot read snippet file: {e}\n")
        return 2

    print(json.dumps(evaluate(base_text, head_text, args.registry_stable,
                              args.registry_beta)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
