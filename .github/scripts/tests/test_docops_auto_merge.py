#!/usr/bin/env python3
"""Network-free tests for the pure helpers in docops_auto_merge.py.

The orchestrator's I/O (gh, webhook) is not exercised here; these cover the
decision logic that decides whether a PR is even a candidate and what to do with it,
plus the automation profiles that drive it. The Docker Hub lookup is exercised
through an injected fetch, so no network is used.

Run: python3 .github/scripts/tests/test_docops_auto_merge.py
"""
import importlib.util
import json
import os
import re
import urllib.error
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRIPT = HERE.parent / "docops_auto_merge.py"

os.environ.setdefault("GH_REPO", "n8n-io/n8n-docs")

spec = importlib.util.spec_from_file_location("dam", SCRIPT)
dam = importlib.util.module_from_spec(spec)
spec.loader.exec_module(dam)

MARKER = "<!-- docops:automation=version-snippet -->"
BRANCH_RE = re.compile(r"^doc-[0-9]+-update-version-snippet$")
ALLOWED = {"its-imad"}
SNIPPET = "docs/reusable-content/.gitbook/includes/self-hosting/installation/latest-next-version.md"
DOCKER_HUB_BYTES = (HERE / "fixtures" / "docker_hub" / "tags-2026-12-03.json").read_bytes()


def snippet(stable, beta):
    return ("{% hint style=\"info\" %}\n"
            f"Current `stable`: {stable}\n"
            f"Current `beta`: {beta}\n"
            "{% endhint %}\n")


def unreachable(url):
    raise OSError("Docker Hub unreachable")


def hub_tag(name, amd64_digest):
    return {"name": name, "images": [
        {"architecture": "amd64", "os": "linux", "digest": amd64_digest},
        {"architecture": "arm64", "os": "linux", "digest": "sha256:arm-" + name}]}


def filler_page(n):
    """100 version tags that match neither alias (older releases, other digests)."""
    return [hub_tag(f"2.{n}.{i}", f"sha256:old-{n}-{i}") for i in range(100)]


class FakeHub:
    """Serves the Docker Hub URLs docker_hub_versions() reads, with no network.

    aliases: {"stable": tag or None (None -> HTTP 404), "beta": ...}
    pages:   list of `results` lists for the version-tag list, in order; or a
             function page_number -> results for an endless list.
    """

    def __init__(self, aliases, pages, next_url=None):
        self.aliases, self.pages, self.next_url = aliases, pages, next_url
        self.version_pages_read = 0

    def _page_url(self, n):
        return dam.DOCKER_HUB_VERSION_TAGS + f"&page={n}"

    def __call__(self, url):
        if url.startswith(dam.DOCKER_HUB_TAG) and "?" not in url:
            name = url[len(dam.DOCKER_HUB_TAG):]
            tag = self.aliases.get(name)
            if tag is None:
                raise urllib.error.HTTPError(url, 404, "Not Found", None, None)
            return json.dumps(tag).encode()
        if url.startswith(dam.DOCKER_HUB_VERSION_TAGS_PREFIX):
            m = re.search(r"&page=(\d+)$", url)
            n = int(m.group(1)) if m else 1
            self.version_pages_read += 1
            if callable(self.pages):
                results, more = self.pages(n), True
            else:
                results, more = self.pages[n - 1], n < len(self.pages)
            nxt = self.next_url or (self._page_url(n + 1) if more else None)
            return json.dumps({"count": 0, "next": nxt, "results": results}).encode()
        raise AssertionError(f"unexpected URL {url}")

checks = []


def check(name, cond):
    checks.append((name, bool(cond)))


def pr(**kw):
    """A minimal PR object with sane, passing defaults; override per test."""
    base = {
        "state": "open",
        "body": MARKER,
        "user": {"login": "its-imad"},
        "head": {"ref": "doc-2269-update-version-snippet",
                 "repo": {"full_name": "n8n-io/n8n-docs"}},
        "draft": False,
        "labels": [],
    }
    base.update(kw)
    return base


def gate(p):
    return dam.gate_reason(p, MARKER, ALLOWED, BRANCH_RE)


class FakeRun:
    returncode, stdout, stderr = 0, "", ""


def run_shadow_cases():
    """Drive handle_pr with fake I/O. Records every `gh` call and outcome POST."""
    dep_path = "docs/integrations/builtin/deprecated-nodes.md"
    names = ("get_pr", "changed_files", "get_file", "failed_required_checks",
             "pr_comment_bodies", "post_outcome", "gh")
    saved = {n: getattr(dam, n) for n in names}
    saved_repo = os.environ.get("GH_REPO")
    os.environ["GH_REPO"] = "n8n-io/n8n-docs"

    def run(shadow, verdict, files=None, failing=(), comments=(), delivered=True):
        calls, outcomes = [], []
        state = {"comments": list(comments)}
        obj = pr(body=dam.PROFILES["deprecated-nodes"]["marker"],
                 head={"ref": "docfather/doc-2760", "sha": "abc123",
                       "repo": {"full_name": "n8n-io/n8n-docs"}},
                 base={"ref": "main"})

        def fake_gh(args, check=True):
            calls.append(args)
            if args[:2] == ["pr", "comment"]:
                state["comments"].append(args[args.index("-b") + 1])
            return FakeRun()

        def fake_post(ctx, v, reason="", failing=""):
            outcomes.append((v, ctx.get("flow")))
            return delivered

        dam.get_pr = lambda repo, n: obj
        dam.changed_files = lambda repo, n: files if files is not None else [dep_path]
        dam.get_file = lambda repo, path, ref: "page"
        dam.failed_required_checks = lambda repo, n, req: list(failing)
        dam.pr_comment_bodies = lambda repo, n: list(state["comments"])
        dam.post_outcome = fake_post
        dam.gh = fake_gh
        cfg = dam.load_cfg("deprecated-nodes")
        cfg["shadow"] = shadow
        cfg["verdict"] = lambda b, h, io: {"verdict": verdict, "reason": "test reason"}
        red = dam.handle_pr("n8n-io/n8n-docs", cfg, 1)
        return red, calls, outcomes, state["comments"]

    def acted(calls):
        """Calls that change the PR: approve, merge, close, a label."""
        out = []
        for a in calls:
            if "--approve" in a or a[:2] in (["pr", "merge"], ["pr", "close"]) \
                    or "--add-label" in a:
                out.append(a)
        return out

    try:
        red, calls, outcomes, comments = run(True, "merge")
        check("shadow + merge verdict: nothing approved, merged or labelled",
              not acted(calls) and not red)
        check("shadow + merge verdict: outcome shadow_merge with the flow name",
              outcomes == [("shadow_merge", "deprecated-nodes")])
        check("shadow + merge verdict: one comment with the would=merge marker",
              len(comments) == 1 and "would=merge" in comments[0])
        check("shadow + merge verdict: a neutral check run",
              any("conclusion=neutral" in a for c in calls for a in c))

        red, calls, outcomes, comments = run(True, "merge", comments=comments)
        check("shadow: the next sweep on the same SHA reports nothing again",
              outcomes == [] and len(comments) == 1 and not acted(calls))

        red, calls, outcomes, comments = run(True, "escalate")
        check("shadow + escalate verdict: no label, run not red, shadow_escalate sent",
              not acted(calls) and not red and outcomes == [("shadow_escalate", "deprecated-nodes")])

        red, calls, outcomes, _ = run(True, "merge", files=[dep_path, "docs/x.md"])
        check("shadow + extra file: would escalate, nothing done",
              not acted(calls) and not red and outcomes[0][0] == "shadow_escalate")

        red, calls, outcomes, _ = run(True, "merge", failing=["runner / vale"])
        check("shadow + failing required check: would escalate, nothing done",
              not acted(calls) and not red and outcomes[0][0] == "shadow_escalate")

        red, calls, outcomes, comments = run(True, "merge", delivered=False)
        check("shadow: outcome not delivered -> no marker comment, so it retries",
              comments == [] and not acted(calls))

        red, calls, outcomes, _ = run(False, "merge")
        check("armed (shadow False) + merge verdict: approves and enables auto-merge",
              any("--approve" in a for a in calls)
              and any(a[:2] == ["pr", "merge"] for a in calls) and not red)

        red, calls, outcomes, _ = run(False, "escalate")
        check("armed + escalate verdict: label set and the run turns red",
              red and any("--add-label" in a for a in calls)
              and outcomes == [("escalate", "deprecated-nodes")])
    finally:
        for n, f in saved.items():
            setattr(dam, n, f)
        if saved_repo is None:
            os.environ.pop("GH_REPO", None)
        else:
            os.environ["GH_REPO"] = saved_repo


def main():
    # --- gate: the happy path passes ---
    check("valid PR passes the gate", gate(pr()) is None)

    # --- gate: each rejection reason ---
    check("closed PR is skipped", gate(pr(state="closed")) is not None)
    check("missing marker is skipped", gate(pr(body="just a normal PR")) is not None)
    check("disallowed author is skipped", gate(pr(user={"login": "randouser"})) is not None)
    check("wrong branch is skipped",
          gate(pr(head={"ref": "feature/x", "repo": {"full_name": "n8n-io/n8n-docs"}})) is not None)
    check("fork head is skipped",
          gate(pr(head={"ref": "doc-1-update-version-snippet",
                        "repo": {"full_name": "fork/n8n-docs"}})) is not None)
    check("draft is skipped", gate(pr(draft=True)) is not None)
    check("a PR into main passes", gate(pr(base={"ref": "main"})) is None)
    check("a PR into another branch is skipped",
          gate(pr(base={"ref": "doc-2757-test-lowered"})) is not None)
    check("kill-switch label is skipped",
          gate(pr(labels=[{"name": "status:do-not-merge"}])) is not None)

    # --- only_expected_files_changed ---
    check("exactly the snippet -> true",
          dam.only_expected_files_changed([SNIPPET], [SNIPPET]))
    check("snippet + another file -> false",
          not dam.only_expected_files_changed([SNIPPET, "docs/other.md"], [SNIPPET]))
    check("a different single file -> false",
          not dam.only_expected_files_changed(["docs/other.md"], [SNIPPET]))
    check("no files -> false", not dam.only_expected_files_changed([], [SNIPPET]))
    check("blank entries are ignored",
          dam.only_expected_files_changed([SNIPPET, "  "], [SNIPPET]))
    check("order does not matter",
          dam.only_expected_files_changed(["b.md", "a.md"], ["a.md", "b.md"]))

    # --- action_for_verdict ---
    check("merge -> arm", dam.action_for_verdict("merge") == "arm")
    check("close_outdated -> close", dam.action_for_verdict("close_outdated") == "close")
    check("escalate -> escalate", dam.action_for_verdict("escalate") == "escalate")
    check("unknown verdict -> escalate", dam.action_for_verdict("weird") == "escalate")

    # --- branch -> linear key, body -> slack ts ---
    # Both live branch shapes must parse. The DocFather index flows use Linear's own
    # branch name (`docfather/doc-2456`, no trailing slug); if that stops resolving,
    # the outcome webhook silently stops closing tickets.
    check("linear key from snippet branch",
          dam.linear_key_from_branch("doc-2269-update-version-snippet") == "DOC-2269")
    check("linear key from docfather branch",
          dam.linear_key_from_branch("docfather/doc-2456") == "DOC-2456")
    check("linear key is upper-cased",
          dam.linear_key_from_branch("DocFather/DOC-2456") == "DOC-2456")
    check("linear key empty when no match", dam.linear_key_from_branch("feature/x") == "")
    check("linear key empty on None", dam.linear_key_from_branch(None) == "")
    check("slack ts parsed",
          dam.slack_ts_from_body("x <!-- docops:slack-ts=1788340471.047 --> y") == "1788340471.047")
    check("slack ts empty when absent", dam.slack_ts_from_body("no ts here") == "")

    # --- automation profiles ---
    profiles = dam.PROFILES
    check("four automations are registered", len(profiles) == 4)
    check("every profile has the required keys",
          all({"paths", "content_path", "marker", "branch_re", "merged_title_search",
               "check_name", "approve_body", "supports_close", "verdict",
               "merged_extra"} <= set(p) for p in profiles.values()))
    names = [p["check_name"] for p in profiles.values()]
    # Two automations sharing a check-run name would overwrite each other's result
    # when both report on the same head SHA.
    check("check-run names are unique per automation", len(set(names)) == len(names))
    markers = [p["marker"] for p in profiles.values()]
    check("markers are unique per automation", len(set(markers)) == len(markers))
    check("only the version snippet can close_outdated",
          [k for k, v in profiles.items() if v["supports_close"]] == ["version-snippet"])

    # The two index flows share a branch pattern; the marker is what tells them apart.
    space, reusable = profiles["space-index"], profiles["reusable-content-index"]
    check("index branches match docfather/doc-<n>",
          bool(space["branch_re"].match("docfather/doc-2456")))
    check("index branches reject a slugged branch",
          not space["branch_re"].match("docfather/doc-2456-something"))
    check("space and reusable markers differ",
          space["marker"] != reusable["marker"])

    # The deprecated-nodes flow (DOC-2757) also uses docfather/doc-<n> branches.
    dep = profiles["deprecated-nodes"]
    check("deprecated-nodes touches only its page",
          dep["paths"] == ["docs/integrations/builtin/deprecated-nodes.md"])
    check("deprecated-nodes branches match docfather/doc-<n>",
          bool(dep["branch_re"].match("docfather/doc-2760")))
    # Use the real page, so the verdict reaches the identical-page guard instead of
    # failing to parse.
    live_dep = (HERE.parents[2] / "docs/integrations/builtin/deprecated-nodes.md").read_text(
        encoding="utf-8")
    same = dep["verdict"](live_dep, live_dep, {})
    check("deprecated-nodes verdict escalates an identical page",
          same["verdict"] == "escalate" and "identical" in same["reason"])

    # --- shadow mode (DOC-2757): only deprecated-nodes, the others are unchanged ---
    check("deprecated-nodes starts in shadow mode", dep.get("shadow") is True)
    check("the other three profiles are not in shadow mode",
          [k for k, v in profiles.items() if v.get("shadow")] == ["deprecated-nodes"])
    m1 = dam.shadow_marker("abc123", "merge")
    check("shadow marker names the SHA and the action",
          "sha=abc123" in m1 and "would=merge" in m1 and m1.startswith("<!--"))
    check("shadow report is found by its marker",
          dam.shadow_already_reported(["hi", "x " + m1 + " y"], m1))
    check("a new head SHA is reported again",
          not dam.shadow_already_reported([m1], dam.shadow_marker("def456", "merge")))
    check("would-escalate on the same SHA is reported after would-merge",
          not dam.shadow_already_reported([m1], dam.shadow_marker("abc123", "escalate")))
    body = dam.shadow_comment("merge", "merge", "2 safe edits", m1)
    check("shadow comment carries the marker, the reason and says a person merges",
          m1 in body and "2 safe edits" in body and "A person reviews and merges" in body)
    check("merged reason in shadow mode says a person merged",
          "by a person" in dam.merged_reason({"shadow": True})
          and "auto-merged" in dam.merged_reason({}))

    # handle_pr end to end with fake I/O: shadow never approves, merges, closes or labels.
    run_shadow_cases()

    # --- load_cfg ---
    # Clear the overrides first: inheriting ALLOWED_AUTHORS or REQUIRED_CHECKS from the
    # caller's shell would make these assertions test the environment, not the defaults.
    saved = {k: os.environ.pop(k, None) for k in ("ALLOWED_AUTHORS", "REQUIRED_CHECKS")}
    try:
        cfg = dam.load_cfg("space-index")
        check("load_cfg resolves the profile",
              cfg["content_path"] == "SPACE_INDEX.md" and cfg["flow"] == "space-index")
        check("load_cfg defaults the allowed authors", cfg["allowed"] == {"its-imad"})
        check("load_cfg defaults the required checks", "runner / vale" in cfg["required"])

        os.environ["ALLOWED_AUTHORS"] = "someone-else"
        check("load_cfg honours an ALLOWED_AUTHORS override",
              dam.load_cfg("space-index")["allowed"] == {"someone-else"})
    finally:
        os.environ.pop("ALLOWED_AUTHORS", None)
        for k, v in saved.items():
            if v is not None:
                os.environ[k] = v

    # --- Docker Hub lookup (injected fetch, no network) ---
    check("alias tags are read directly from the n8nio/n8n repo",
          dam.DOCKER_HUB_TAG == "https://hub.docker.com/v2/repositories/n8nio/n8n/tags/")
    check("version list is filtered to names with a dot, newest first",
          dam.DOCKER_HUB_VERSION_TAGS.startswith(
              "https://hub.docker.com/v2/repositories/n8nio/n8n/tags?")
          and "name=." in dam.DOCKER_HUB_VERSION_TAGS
          and "ordering=last_updated" in dam.DOCKER_HUB_VERSION_TAGS)

    snap = json.loads(DOCKER_HUB_BYTES)["results"]
    snap_aliases = {a: next(t for t in snap if t["name"] == a) for a in ("stable", "beta")}
    snap_versions = [t for t in snap if "." in t["name"]]

    hub = FakeHub(snap_aliases, [snap_versions])
    check("Docker Hub snapshot resolves stable 3.4.3 / beta 3.5.2",
          dam.docker_hub_versions(hub) == ("3.4.3", "3.5.2", None))
    check("snapshot: stops after the first version page", hub.version_pages_read == 1)

    hub = FakeHub(snap_aliases, [filler_page(1), filler_page(2), snap_versions,
                                 filler_page(4)])
    check("versions only on page 3 -> pages through and resolves 3.4.3 / 3.5.2",
          dam.docker_hub_versions(hub) == ("3.4.3", "3.5.2", None))
    check("versions only on page 3 -> stops at page 3", hub.version_pages_read == 3)

    split = [filler_page(1) + [t for t in snap_versions if t["name"] == "3.5.2"],
             filler_page(2) + [t for t in snap_versions if t["name"] == "3.4.3"]]
    hub = FakeHub(snap_aliases, split)
    check("beta on page 1, stable on page 2 -> resolves both",
          dam.docker_hub_versions(hub) == ("3.4.3", "3.5.2", None)
          and hub.version_pages_read == 2)

    hub = FakeHub({"stable": None, "beta": snap_aliases["beta"]}, [snap_versions])
    s, b, err = dam.docker_hub_versions(hub)
    check("stable tag 404 -> no version, `stable` not found",
          s is None and b is None and "`stable` not found" in (err or ""))

    def server_error(url):
        raise urllib.error.HTTPError(url, 500, "Server Error", None, None)
    s, b, err = dam.docker_hub_versions(server_error)
    check("alias tag HTTP 500 -> no version, error names the status",
          s is None and "HTTP 500" in (err or ""))

    hub = FakeHub(snap_aliases, lambda n: filler_page(n))
    s, b, err = dam.docker_hub_versions(hub)
    check("no match in an endless list -> stops after 10 pages",
          hub.version_pages_read == dam.DOCKER_HUB_MAX_PAGES == 10)
    check("no match in 10 pages -> no version, error says so",
          s is None and b is None and "found: none" in (err or "")
          and "searched 10 pages" in (err or ""))

    hub = FakeHub(snap_aliases, [filler_page(1), filler_page(2)])
    s, b, err = dam.docker_hub_versions(hub)
    check("list ends without a match -> no version, error",
          s is None and "found: none" in (err or "") and hub.version_pages_read == 2)

    hub = FakeHub(snap_aliases, [filler_page(1), snap_versions],
                  next_url="https://evil.example/tags?page=2")
    s, b, err = dam.docker_hub_versions(hub)
    check("`next` outside the Docker Hub tag list -> not followed, error",
          s is None and "outside" in (err or "") and hub.version_pages_read == 1)

    s, b, err = dam.docker_hub_versions(unreachable)
    check("Docker Hub unreachable -> no version, error",
          s is None and b is None and "could not read Docker Hub" in (err or ""))
    s, b, err = dam.docker_hub_versions(lambda url: b"<html>rate limited</html>")
    check("Docker Hub returns non-JSON -> no version, error", s is None and err)

    def no_results(url):
        if "?" not in url:
            return json.dumps(snap_aliases[url.rsplit("/", 1)[1]]).encode()
        return b'{"detail": "not found"}'
    s, b, err = dam.docker_hub_versions(no_results)
    check("version list JSON without results -> no version, error",
          s is None and "no results list" in (err or ""))

    # --- version-snippet verdict through the profile, Docker Hub as the source ---
    vs = dam.PROFILES["version-snippet"]["verdict"]

    def io_from(fetch):
        return {"registry_versions": lambda: dam.docker_hub_versions(fetch)}

    ok_io = io_from(FakeHub(snap_aliases, [filler_page(1), snap_versions]))
    check("correct 3.x snippet PR merges against Docker Hub",
          vs(snippet("2.36.7", "2.37.3"), snippet("3.4.3", "3.5.2"), ok_io)["verdict"]
          == "merge")
    check("snippet PR already on main closes as outdated",
          vs(snippet("3.4.3", "3.5.2"), snippet("3.4.3", "3.5.2"), ok_io)["verdict"]
          == "close_outdated")
    check("snippet PR ahead of Docker Hub escalates",
          vs(snippet("3.4.3", "3.5.2"), snippet("3.4.4", "3.5.2"), ok_io)["verdict"]
          == "escalate")
    down = vs(snippet("2.36.7", "2.37.3"), snippet("3.4.3", "3.5.2"), io_from(unreachable))
    check("Docker Hub unreachable -> snippet PR escalates",
          down["verdict"] == "escalate" and "Docker Hub" in down["reason"])

    stable_digest = next(i["digest"] for i in snap_aliases["stable"]["images"]
                         if i["architecture"] == "amd64")
    two = vs(snippet("2.36.7", "2.37.3"), snippet("3.4.3", "3.5.2"),
             io_from(FakeHub(snap_aliases,
                             [snap_versions + [hub_tag("3.4.4", stable_digest)]])))
    check("stable maps to two versions -> snippet PR escalates",
          two["verdict"] == "escalate" and "exactly one" in two["reason"])

    missing = vs(snippet("2.36.7", "2.37.3"), snippet("3.4.3", "3.5.2"),
                 io_from(FakeHub({"stable": None, "beta": snap_aliases["beta"]},
                                 [snap_versions])))
    check("missing stable tag (404) -> snippet PR escalates",
          missing["verdict"] == "escalate" and "`stable` not found" in missing["reason"])

    check("approve text names Docker Hub, not npm",
          "Docker Hub" in dam.PROFILES["version-snippet"]["approve_body"]
          and "npm" not in dam.PROFILES["version-snippet"]["approve_body"])

    # --- verdicts reachable through the profiles ---
    space_index = (
        "# Space index\n\n"
        "| Folder | Space ID | Title | Visibility |\n"
        "|--------|----------|-------|------------|\n"
        "| `build` | `rPN1zU5jaYNvwH7RzxqA` | Build | public |\n"
    )
    v = dam.PROFILES["space-index"]["verdict"](space_index, space_index, {})
    check("identical space index does not merge", v["verdict"] == "escalate")
    changed = space_index + "| `deploy` | `jm0ZYRpZIPWge2ZSiDYO` | Deploy | public |\n"
    check("a changed space index merges through the profile",
          dam.PROFILES["space-index"]["verdict"](space_index, changed, {})["verdict"]
          == "merge")

    reusable_index = (
        "# Reusable content index\n\n"
        "| ID | Name | Parent space | Include snippet | Preview | Used in |\n"
        "|----|------|--------------|-----------------|---------|---------|\n"
        "| `KbKP88R2IFii1k97togq` | agent-search-endpoint | `GixZThfitWP21x2gQFpD` "
        "| `{% include \"x\" %}` | preview text | docs/a.md |\n"
    )
    rv = dam.PROFILES["reusable-content-index"]["verdict"]
    check("identical reusable index does not merge",
          rv(reusable_index, reusable_index, {})["verdict"] == "escalate")
    check("a changed reusable index merges through the profile",
          rv(reusable_index,
             reusable_index.replace("preview text", "edited preview"), {})["verdict"]
          == "merge")


if __name__ == "__main__":
    main()
    failed = [n for n, ok in checks if not ok]
    for n, ok in checks:
        print(("PASS" if ok else "FAIL"), "-", n)
    print("=" * 70)
    print(f"{len(checks) - len(failed)}/{len(checks)} passed")
    raise SystemExit(1 if failed else 0)
