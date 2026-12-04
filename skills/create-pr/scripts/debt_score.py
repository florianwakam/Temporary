"""Predicted Debt score of a branch, from the diff against a base and the accidental debt the reviewer judged.

Two classes of debt. Technical debt stays local and reversible: a task tag (TODO, FIXME, XXX, HACK) or a bypass of
the analyser, a hook or a test; together it costs at most 3 points. Accidental debt spreads its interest beyond the
change: inheritance, a helper, shared code, a new dependency, or what the reviewer judged (a missing contract, an
owner left out, another team reached); it costs 3 points or more and caps the score by how far it reaches. A diff
that brings its counter-measure (three subclasses, an owner, an ADR) turns it back into technical debt.
Usage: debt_score.py [base] [--accidental SCOPE[+irreversible] EVIDENCE]..., base defaulting to origin/main.
"""

import argparse
import re
import subprocess
import sys
from dataclasses import dataclass, field

TOP = 10
BACKLOG = "docs/backlog/"
BACKLOG_PATH = re.compile(r"docs/backlog/\S*")
COST = {"tracked": 1, "test-scope": 1, "justified": 1, "mitigated": 1, "untracked": 2, "bypass": 2, "skipped-test": 2}
TECHNICAL_CAP = 3
SCOPES = {"module": (3, 7), "projects": (4, 5), "teams": (6, 4)}
IRREVERSIBLE = 1
SCOPE_TEXT = {"module": "one module", "projects": "several projects", "teams": "other teams"}
SKIPPED_FILES = re.compile(
    r"(\.mdx?|\.baseline|\.lock|lock\.json|lock\.yaml|\.Designer\.cs|ModelSnapshot\.cs|\.g\.cs)$|\.generated\."
)
TEST_FILE = re.compile(
    r"(^|/)(tests?|__tests__|spec)/|\.Tests?/|Tests?\.cs$|(^|/)test_[^/]*\.py$|_test\.(py|go|rs)$|\.(spec|test)\.[jt]sx?$"
)
BYPASSES = {"bypass", "justified"}
SLASH = re.compile(r"//|/\*|^\*")
HASH = re.compile(r"#")
DASHES = re.compile(r"--")
XML = re.compile(r"<!--")
COMMENTS = {
    **dict.fromkeys(
        "cs ts tsx js jsx mjs cjs rs go java kt scala swift c cpp h hpp css scss jsonc".split(), SLASH
    ),
    **dict.fromkeys("sh bash zsh py rb yml yaml toml jq tf hcl ps1 r mk editorconfig env cfg ini conf".split(), HASH),
    **dict.fromkeys("sql lua hs".split(), DASHES),
    **dict.fromkeys("xml csproj props targets html svg xaml resx".split(), XML),
}
ANY_COMMENT = re.compile(r"//|/\*|#")
REASON_WORDS = 3
WORD = re.compile(r"[A-Za-z]{2,}")
RULE_ID = re.compile(r"\b([A-Z]{1,4}\d{2,5}|[a-z]+(::|-)[a-z_-]+)\b")
MAT_TAG = re.compile(r"\b(TODO|FIXME|XXX|HACK)\b")
OPENING_TAG = re.compile(r"^[/*#!<>\-\s]*(todo|fixme|xxx|hack)\b", re.IGNORECASE)
CODE_SPAN = re.compile(r"`[^`]*`")
LINE_START_BYPASSES = re.compile(
    r"^(#pragma warning disable|\[(assembly: )?SuppressMessage\(|<NoWarn>|#!?\[allow\(|"
    r"dotnet_diagnostic\.\S+\.severity\s*=\s*(none|silent|suggestion)|<TreatWarningsAsErrors>false|"
    r"\[(assembly: )?ExcludeFromCodeCoverage\b[^\]]*\]|<AssemblyAttribute Include=\"[\w.]*ExcludeFromCodeCoverage\w*\"\s*/?>)",
    re.IGNORECASE,
)
COMMENT_BYPASSES = re.compile(r"NOSONAR|eslint-disable|@ts-ignore|@ts-expect-error|noqa|type:\s*ignore|shellcheck disable")
HOOK_BYPASS = re.compile(r"\bSKIP_(COVERAGE_CHECK|HARNESS_BUDGET)=1\b")
SKIPPED_TESTS = re.compile(
    r"^(\[Ignore\b|\[(Fact|Theory|Test|TestCase)\(.*\bSkip\s*=|@pytest\.mark\.skip|@unittest\.skip|#\[ignore\]|"
    r"(it|test|describe)\.skip\(|x(it|describe)\()"
)
CSHARP = re.compile(r"\.cs$")
TYPE = re.compile(
    r"^(?:(?:public|internal|protected|private|sealed|static|abstract|partial|readonly|ref|unsafe)\s+)*"
    r"(?:class|record|interface|struct|enum)\s+(\w+)"
)
ABSTRACT = re.compile(r"^(?:(?:public|internal|protected|private|partial)\s+)*abstract\s+(?:partial\s+)?(?:class|record)\s+(\w+)")
PUBLIC = re.compile(r"^public\s")
SHARED_PATH = re.compile(r"(^|/)(Common|Shared)/|\.(Common|Shared)(/|\.)")
HELPER_PATH = re.compile(r"(^|/)(Helpers?|Utils?|Utilities)/")
HELPER_NAME = re.compile(r"(Helpers?|Utils?|Utilities|Manager)$")
PACKAGE = re.compile(r"<PackageReference\s+Include=\"([^\"]+)\"")
ADR_PATH = re.compile(r"architecture decision record/|(^|/)adrs?/", re.IGNORECASE)
OWNERS_PATH = re.compile(r"(^|/)CODEOWNERS$")
MITIGATIONS = {"inheritance": "three subclasses in the diff", "shared-code": "an owner added to CODEOWNERS", "dependency": "an ADR in the diff"}
HUNK = re.compile(r"^@@ -\d+(?:,\d+)? \+(\d+)(?:,\d+)? @@")


@dataclass
class Finding:
    kind: str
    path: str
    line: int
    text: str
    scope: str = None
    irreversible: bool = False

    @property
    def cost(self):
        if self.scope is None:
            return COST[self.kind]
        return SCOPES[self.scope][0] + (IRREVERSIBLE if self.irreversible else 0)


@dataclass
class Judged:
    scope: str
    irreversible: bool
    evidence: str


@dataclass
class Score:
    value: int
    findings: list = field(default_factory=list)
    repaid: int = 0
    technical_capped: int = 0
    cap: int = TOP


def outside_strings(line, position):
    """True when `position` is not inside a quoted string or a code span: an even number of each quote precedes it."""
    before = line[:position]
    return all(before.count(quote) % 2 == 0 for quote in ('"', "'", "`"))


def comment_tokens(path):
    """How comments open in this file's language: by extension, or `#` and `//` when unknown."""
    name = path.rsplit("/", 1)[-1].lower()
    extension = name.rsplit(".", 1)[-1] if "." in name else name
    return COMMENTS.get(extension, HASH if name in ("dockerfile", "makefile", "justfile") else ANY_COMMENT)


def comment(line, tokens):
    """The comment part of a line, or None."""
    for match in tokens.finditer(line):
        if outside_strings(line, match.start()):
            return line[match.start():]
    return None


def bypass_kind(after):
    """A bypass states its reason when the text after the directive, rule ids aside, holds a few words."""
    reason = RULE_ID.sub("", BACKLOG_PATH.sub("", after))
    return "justified" if len(WORD.findall(reason)) >= REASON_WORDS else "bypass"


def comment_only(line, path):
    """The comment of a line holding nothing else, or None."""
    code = line.strip()
    remark = comment(code, comment_tokens(path))
    return remark if remark is not None and remark == code else None


def accidental(line, path):
    """The accidental debt a production C# line declares, as (kind, scope, type name), or None."""
    if not CSHARP.search(path) or TEST_FILE.search(path):
        return None
    code = line.strip()
    declared = TYPE.match(code)
    if not declared:
        return None
    name = declared.group(1)
    if PUBLIC.match(code) and SHARED_PATH.search(path):
        return "shared-code", "projects", name
    abstract = ABSTRACT.match(code)
    if abstract:
        return "inheritance", "module", name
    if HELPER_PATH.search(path) or HELPER_NAME.search(name):
        return "helper", "module", name
    return None


def marker(line, path):
    """The kind of debt marker a line holds, or None."""
    code = line.strip()
    if SKIPPED_TESTS.match(code):
        return "skipped-test"
    start = LINE_START_BYPASSES.match(code)
    if start:
        return bypass_kind(code[start.end():])
    hook = HOOK_BYPASS.search(code)
    if hook and outside_strings(code, hook.start()):
        return bypass_kind(code[hook.end():])
    remark = comment(code, comment_tokens(path))
    if remark is None:
        return None
    directive = COMMENT_BYPASSES.search(remark)
    if directive:
        return bypass_kind(remark[directive.end():])
    text = CODE_SPAN.sub("", BACKLOG_PATH.sub("", remark))
    if MAT_TAG.search(text) or OPENING_TAG.match(text):
        return "tag"
    return None


def derived_count(name, lines):
    base = re.compile(rf":\s*(?:[\w.]+\.)?{re.escape(name)}\b")
    return sum(1 for line in lines if base.search(line))


def mitigated(finding, name, context):
    if finding.kind == "inheritance":
        return derived_count(name, context["csharp"]) >= 3
    if finding.kind == "shared-code":
        return context["owners"]
    if finding.kind == "dependency":
        return context["adr"]
    return False


def scan(diff):
    """Every added line's debt, with what the whole diff tells about its counter-measures."""
    findings, typed, repaid = [], [], 0
    context = {"csharp": [], "owners": False, "adr": False, "removed_packages": set()}
    path, number, previous = None, 0, ""
    for raw in diff.splitlines():
        if raw.startswith("+++ "):
            path = raw[6:] if raw.startswith("+++ b/") else None
            if path:
                context["adr"] |= bool(ADR_PATH.search(path))
            continue
        if raw.startswith("--- ") or path is None:
            continue
        if OWNERS_PATH.search(path) and raw.startswith("+") and raw[1:].strip() and not raw[1:].lstrip().startswith("#"):
            context["owners"] = True
        if SKIPPED_FILES.search(path):
            continue
        hunk = HUNK.match(raw)
        if hunk:
            number, previous = int(hunk.group(1)), ""
            continue
        if raw.startswith("-"):
            package = PACKAGE.search(raw)
            if package:
                context["removed_packages"].add(package.group(1))
            repaid += marker(raw[1:], path) is not None
            continue
        if not raw.startswith("+"):
            continue
        line = raw[1:]
        if CSHARP.search(path):
            context["csharp"].append(line)
        kind = marker(line, path)
        if kind is not None:
            tracked = BACKLOG in line or BACKLOG in previous
            kind = "tracked" if tracked else ("untracked" if kind == "tag" else kind)
            above = comment_only(previous, path)
            if kind == "bypass" and above is not None and bypass_kind(above) == "justified":
                kind = "justified"
            kind = "test-scope" if kind in BYPASSES and TEST_FILE.search(path) else kind
            findings.append(Finding(kind, path, number, line.strip()))
        declared = accidental(line, path)
        if declared is not None:
            typed.append((Finding(declared[0], path, number, line.strip(), declared[1]), declared[2]))
        package = PACKAGE.search(line)
        if package and not TEST_FILE.search(path):
            typed.append((Finding("dependency", path, number, line.strip(), "module"), package.group(1)))
        previous, number = line, number + 1
    for finding, name in typed:
        if finding.kind == "dependency" and name in context["removed_packages"]:
            continue
        if mitigated(finding, name, context):
            finding.kind, finding.scope = "mitigated", None
        findings.append(finding)
    return findings, repaid


def score(diff, judged=()):
    findings, repaid = scan(diff)
    findings += [Finding("judged", None, None, item.evidence, item.scope, item.irreversible) for item in judged]
    technical = sum(f.cost for f in findings if f.scope is None)
    accidental_cost = sum(f.cost for f in findings if f.scope is not None)
    cap = min([SCOPES[f.scope][1] for f in findings if f.scope is not None], default=TOP)
    credit = 0 if accidental_cost else repaid
    value = max(0, min(cap, TOP - min(technical, TECHNICAL_CAP) - accidental_cost + credit))
    return Score(value, findings, repaid, max(0, technical - TECHNICAL_CAP), cap)


def colour(value):
    return "🟢" if value >= 8 else ("🟡" if value >= 5 else "🔴")


def describe(finding):
    if finding.scope is None:
        label = finding.kind
        if finding.kind == "mitigated":
            label = "mitigated accidental debt"
    else:
        reversible = ", irreversible" if finding.irreversible else ""
        label = f"accidental, {SCOPE_TEXT[finding.scope]}{reversible}: {finding.kind}"
    if finding.path is None:
        return f"  - −{finding.cost}: {label}: {finding.text}"
    return f"  - −{finding.cost}: {label}: `{finding.path}:{finding.line}` `{finding.text}`"


def fold(result):
    lines = [f"<details><summary><h3>🧾 Debt — {colour(result.value)} {result.value}/10</h3></summary>", ""]
    lines.append(f"- **Why {result.value}/10**:")
    if not result.findings and not result.repaid:
        lines.append("  - no debt added or removed")
    lines += [describe(finding) for finding in result.findings]
    if result.technical_capped:
        lines.append(f"  - +{result.technical_capped}: technical debt costs at most {TECHNICAL_CAP} points")
    if result.cap < TOP:
        lines.append(f"  - capped at {result.cap}: accidental debt reaching {cap_reach(result)}")
    if result.repaid:
        accidental_added = any(f.scope is not None for f in result.findings)
        counted = ", not counted: accidental debt added" if accidental_added else ""
        lines.append(f"  - +{result.repaid}: {result.repaid} debt marker(s) removed{counted}")
    lines += ["", "</details>"]
    return "\n".join(lines)


def cap_reach(result):
    return next(SCOPE_TEXT[scope] for scope, (_, cap) in SCOPES.items() if cap == result.cap)


def judged_item(scope, evidence):
    reach, _, flag = scope.partition("+")
    if reach not in SCOPES or flag not in ("", "irreversible"):
        raise argparse.ArgumentTypeError(f"scope {scope}: expected module, projects or teams, optionally +irreversible")
    return Judged(reach, flag == "irreversible", evidence)


def main(arguments):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("base", nargs="?", default="origin/main")
    parser.add_argument("--accidental", nargs=2, action="append", default=[], metavar=("SCOPE", "EVIDENCE"))
    options = parser.parse_args(arguments)
    try:
        judged = [judged_item(scope, evidence) for scope, evidence in options.accidental]
    except argparse.ArgumentTypeError as error:
        parser.error(str(error))
    command = ["git", "diff", "-U0", f"{options.base}...HEAD"]
    diff = subprocess.run(command, capture_output=True, text=True, check=True).stdout
    print(fold(score(diff, judged)))


if __name__ == "__main__":
    main(sys.argv[1:])
