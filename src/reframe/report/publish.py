"""`reframe publish`: a cleaned copy of a run's reports, for people who don't run Reframe (docs/sharing.md, S-01).

The copy holds AWS Transform's review (aws/) and its own catalog and coverage report (aws/transform/), Claude's review
(claude/) and the plugin's own report and map, with its brief when asked for (claude/plugin/), the comparison
(comparison/), the reconciled review (reconciled/), the design and the prototype (design/), and an index page. With
--with-source it also holds every source file's page with the rules marked on it (code/, RV-01); without, the reviews'
citations link to the code host, if any, since the pages copy the whole source. The
Reframe pages are rendered again from their data with links that work inside the copy, and every page gets a bar that
says where it is and links to the other parts. Every file is then cleaned of the run's identifiers, and the whole copy is checked
for each kind; if any is left, nothing is written and the file is named.
"""

from __future__ import annotations

import hashlib
import html
import json
import os
import re
import shutil
import sys
import tempfile
from pathlib import Path
from typing import Any, Iterable

from reframe.claude.retrieve import BRIEF
from reframe.claude.retrieve import PAGES as PLUGIN_PAGES
from reframe.core.errors import Outcome, Stop
from reframe.core.runfolder import RunFolder, iso

UUID = re.compile(r"(?<![0-9a-f])[0-9a-f]{8}[-_][0-9a-f]{4}[-_][0-9a-f]{4}[-_][0-9a-f]{4}[-_][0-9a-f]{12}(?![0-9a-f])", re.I)
ARN = re.compile(r"\barn:aws[a-z-]*:[a-z0-9-]*:[a-z0-9-]*:\d{0,12}:[^\s\"'<>\\]+", re.I)
S3_URI = re.compile(r"\bs3://[a-z0-9][a-z0-9.\-]{1,62}", re.I)
EMAIL = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")
ACCOUNT = re.compile(r"(?<![\d.])\d{12}(?![\d.])")
# a key that should never be in a run's files; if one is, the copy has it replaced and the check names it
API_KEY = re.compile(r"\bsk-ant-[A-Za-z0-9_-]{16,}")


class Cleaner:
    """The run's own identifiers, and the generic kinds, replaced by placeholders.

    `generic` (the default, for anything published) also replaces every e-mail address and ID. A package copied out for
    the team that builds from it (P4-08, after review) passes generic=False: it keeps the e-mail addresses and IDs that
    are the application's own data, such as a validation rule's sample address or a golden case's input, and is still
    cleaned of the account, ARNs, S3 locations, the AWS profile, the run's resources, local paths and API keys."""

    def __init__(self, folder: RunFolder, generic: bool = True, with_profile: bool = True) -> None:
        self.generic = generic
        state = folder.state
        self.exact: list[tuple[str, str]] = []
        account = str(state.get("account") or "")
        if re.fullmatch(r"\d{12}", account):
            self.exact.append((account, "<account>"))
        home = str(Path.home())
        # the workspace the run lives in (<workspace>/.reframe/<project>/<run>), before the home folder that holds it:
        # its folder names can say whose machine or which organisation it is
        base = folder.root.parent.parent
        if base.name == ".reframe" and base.parent not in (Path.home(), Path(base.parent.anchor)):
            workspace = str(base.parent)
            self.exact.append((workspace, "<workspace>"))
            if workspace.startswith(home + os.sep):
                self.exact.append(("~" + workspace[len(home):], "<workspace>"))
        self.exact.append((home, "~"))
        user = os.environ.get("USER", "")
        if len(user) >= 4:
            self.exact.append((f"/Users/{user}", "~"))
        profile = str(state.get("profile") or "")
        self.profile = re.compile(rf"(?<![\w-]){re.escape(profile)}(?![\w-])") if len(profile) >= 3 and with_profile else None
        project, run = state.get("project", ""), folder.root.name
        self.resources = re.compile(rf"\breframe-{re.escape(project)}-{run}[a-z0-9-]*", re.I) if project else None

    def clean(self, text: str) -> str:
        text = ARN.sub("<arn>", text)  # first: an ARN holds the account ID, which would no longer match once replaced
        for old, new in self.exact:
            text = text.replace(old, new)
        text = S3_URI.sub("s3://<bucket>", text)
        if self.resources is not None:
            text = self.resources.sub("<run resource>", text)
        if self.generic:
            # each distinct ID gets a stable stand-in, so keys and links that use it stay unique
            text = UUID.sub(lambda m: "id-" + hashlib.sha256(m.group(0).lower().replace("_", "-").encode()).hexdigest()[:10], text)
            text = EMAIL.sub("<email>", text)
        text = API_KEY.sub("<api key>", text)
        if self.profile is not None:
            text = self.profile.sub("<profile>", text)
        return text

    def left(self, text: str) -> list[str]:
        found = []
        kinds = [("an ARN", ARN), ("an S3 location", re.compile(r"s3://(?!<bucket>)[a-z0-9]", re.I)), ("an API key", API_KEY)]
        if self.generic:
            kinds += [("an ID", UUID), ("an e-mail address", EMAIL)]
        for name, pattern in kinds:
            if pattern.search(text):
                found.append(name)
        for old, _ in self.exact:
            if old in text:
                found.append("an account ID" if old.isdigit() else "a local path")
        if self.profile is not None and self.profile.search(text):
            found.append("the AWS profile name")
        if self.resources is not None and self.resources.search(text):
            found.append("a run resource name")
        return found


def run_keys(folder: RunFolder, keys: Iterable[str]) -> dict[str, str]:
    """Each key as a published copy names it (cleaned: an AWS Transform ID becomes a stand-in) -> the key the run uses,
    for every key that cleaning changes. A review downloaded from a published copy names items by the cleaned keys."""
    cleaner = Cleaner(folder)
    return {cleaned: key for key in keys if (cleaned := cleaner.clean(key)) != key}


def _render(template: str, data: dict[str, Any], title: str) -> str:
    payload = json.dumps(data, default=str).replace("<", "\\u003c")
    return template.replace("{{title}}", html.escape(title)).replace("/*DATA*/", payload)


def _retarget(value: Any, moves: dict[str, str]) -> Any:
    text = json.dumps(value, default=str)
    for old, new in moves.items():
        text = text.replace(old, new)
    return json.loads(text)


INDEX = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<style>:root{{--bg:#f6f6f3;--panel:#fff;--ink:#1d1d1b;--muted:#5f5f5a;--line:#e1e0da;--accent:#2f5d8a}}
@media (prefers-color-scheme:dark){{:root{{--bg:#151514;--panel:#1e1e1c;--ink:#ecebe6;--muted:#a5a49e;--line:#33332f;--accent:#8db6df}}}}
body{{margin:0;background:var(--bg);color:var(--ink);font:15px/1.55 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif}}
main{{max-width:900px;margin:0 auto;padding:32px 24px}}a{{color:var(--accent)}}.muted{{color:var(--muted)}}
.card{{display:block;background:var(--panel);border:1px solid var(--line);border-radius:10px;padding:16px 18px;margin-bottom:12px;text-decoration:none;color:var(--ink)}}
.card:hover{{border-color:var(--accent)}}.card h2{{margin:0 0 4px;font-size:18px}}.card p{{margin:0;color:var(--muted)}}
table{{border-collapse:collapse;font-size:14px;margin-top:18px}}td{{padding:4px 14px 4px 0;vertical-align:top}}td:first-child{{color:var(--muted)}}</style></head>
<body><main>
<h1>{heading}</h1>
<p class="muted">{lead}</p>
{cards}
<table>{rows}</table>
<p class="muted" style="margin-top:24px">{footer} Claude's business functions, capabilities and
requirements were generated by Reframe from the plugin's results. Review marks you make stay in your browser; download them from each review.
Published by Reframe {published}{removed}.</p>
</main></body></html>
"""


# macOS keeps these folders private: a browser that has not been given access to one can open the page you open there,
# but not the pages it links to, so every link in a copy published there fails (found 24 November 2026).
PROTECTED = ("Desktop", "Documents", "Downloads")


def protected_folder(target: Path, platform: str = sys.platform, home: Path | None = None) -> str | None:
    """The macOS privacy-protected folder that holds `target`, if any."""
    if platform != "darwin":
        return None
    home = (home or Path.home()).resolve()
    for name in PROTECTED:
        if target.resolve().is_relative_to(home / name):
            return name
    return None


def protected_warning(target: Path) -> str | None:
    """What to tell someone who writes a report into a macOS-protected folder, if they did."""
    name = protected_folder(target)
    if not name:
        return None
    return (f"{target} is inside your {name} folder, which macOS keeps private: unless your browser has access to that folder, index.html "
            "opens but its links do not. Use a folder outside Desktop, Documents and Downloads (for example "
            f"~/reframe-reports/{target.name}), or give the browser access in System Settings > Privacy & Security > Files and Folders.")


def _design_pages(folder: RunFolder) -> dict[str, str]:
    """Pipeline 4's pages as they are in outputs/design/ (the design page, the legacy screens, the flow, the journeys,
    the modern screens and the prototype) and the latest version of the package, all under design/."""
    base = folder.root / "outputs" / "design"
    if not (base / "index.html").is_file():
        return {}
    versions = sorted((int(p.name[1:]), p) for p in (base / "package").glob("v*") if p.is_dir() and p.name[1:].isdigit())
    latest = versions[-1][1] if versions else None
    found = {}
    for p in sorted(base.rglob("*")):
        if not p.is_file() or p.suffix.lower() not in (".html", ".md", ".json"):
            continue
        rel = p.relative_to(base)
        if rel.parts[0] == "package":
            if latest is None or latest not in p.parents:
                continue
            rel = Path("package") / p.relative_to(latest)
        found[f"design/{rel.as_posix()}"] = p.read_text(errors="replace")
    return found


# AWS Transform's own pages, as it wrote them, and where they go in the copy: its business-function catalog (an app whose
# data is in script files, so it opens from any folder) and its specifications with the coverage report
AWS_OWN = (("catalog", "aws/transform/catalog"), ("requirements/spec", "aws/transform/spec"))
AWS_TEXT = (".html", ".css", ".js", ".json", ".md", ".csv", ".yaml", ".yml", ".txt")
AWS_LINKS = {"coverage": "transform/spec/coverage-summary/coverage-report.html", "catalog": "transform/catalog/index.html"}


def _aws_pages(folder: RunFolder) -> dict[str, str]:
    """AWS Transform's own pages, under aws/transform/ (its local server script is left out: the copy needs none)."""
    found = {}
    for source, to in AWS_OWN:
        base = folder.root / "outputs" / source
        if base.is_dir():
            for p in sorted(base.rglob("*")):
                if p.is_file() and p.suffix.lower() in AWS_TEXT:
                    found[f"{to}/{p.relative_to(base).as_posix()}"] = p.read_text(errors="replace")
    return found


# The copy's parts, in reading order: (page, title, in the bar). A part is in a page's breadcrumb when the page is in its
# folder; parts not in the bar are levels of the breadcrumb only.
PARTS = (("index.html", "Overview", True), ("aws/index.html", "AWS Transform's review", True),
         ("aws/transform/catalog/index.html", "AWS Transform's catalog", True),
         ("aws/transform/spec/coverage-summary/coverage-report.html", "AWS Transform's coverage report", True),
         ("claude/index.html", "Claude's review", True), ("claude/plugin/REPORT.html", "The plugin's report", True),
         ("claude/plugin/TOPOLOGY.html", "The plugin's map", False), ("comparison/index.html", "Compared", True),
         ("reconciled/index.html", "Reconciled review", True), ("design/index.html", "The design", True),
         ("design/legacy/index.html", "Legacy screens", False), ("design/prototype/index.html", "Prototype", True),
         ("code/index.html", "Source code", True))
BAR = ('<nav class="rf-crumbs" aria-label="Where you are" style="display:flex;flex-wrap:wrap;justify-content:space-between;gap:4px 18px;'
       "font:13px/1.5 system-ui,-apple-system,'Segoe UI',sans-serif;padding:7px 16px;border-bottom:1px solid rgba(128,128,128,.35)\">"
       '<span>{trail}</span><span>{links}</span></nav>')


def breadcrumb(name: str, text: str, names: Iterable[str]) -> str:
    """A page of the copy with a bar at its top: where it is (Overview › part › page) and a link to every other part,
    so a reader can go back and forth between the reviews, AWS's and the plugin's own pages, the design and the
    prototype. `names` are the copy's pages, which say which parts it has. The package is left as it is: it is handed
    to the team that builds from it. A page published again gets its bar replaced, not a second one."""
    if not name.endswith(".html") or name.startswith("design/package/"):
        return text
    have = set(names)
    parts = [(href, title, bar) for href, title, bar in PARTS if href in have]
    up = "../" * name.count("/")
    e = html.escape

    def folder_of(href: str) -> str:
        return href.rsplit("/", 1)[0] + "/" if "/" in href else ""

    here, own = folder_of(name), name in {href for href, _, _ in parts}
    # a part is a level when it is this page, sits in a folder above it, or heads the folder this page is one of many in
    levels = [(href, title) for href, title, _ in parts
              if href == name or (here.startswith(folder_of(href)) and (folder_of(href) != here or not own))]
    if not levels or levels[-1][0] != name:
        found = re.search(r"<title>(.*?)</title>", text, re.S)
        page = html.unescape(re.sub(r"\s+", " ", found.group(1))).strip() if found else name.rsplit("/", 1)[-1]
        levels.append((name, page[:70] + ("…" if len(page) > 70 else "")))
    trail = " › ".join(f'<b aria-current="page">{e(title)}</b>' if href == name else f'<a href="{up}{href}">{e(title)}</a>'
                       for href, title in levels)
    current = {href for href, _ in levels}
    links = " · ".join(f'<b>{e(title)}</b>' if href in current else f'<a href="{up}{href}">{e(title)}</a>' for href, title, bar in parts
                       if bar and href != "index.html")
    text = re.sub(r'<nav class="rf-crumbs".*?</nav>', "", text, count=1, flags=re.S)
    return re.sub(r"<body[^>]*>", lambda m: m.group(0) + BAR.format(trail=trail, links=links), text, count=1)


def publish(folder: RunFolder, target: Path, with_source: bool = False) -> dict[str, Any]:
    from reframe.claude.workspace import paths
    from reframe.report import build, code, compare
    state = folder.state
    alone = state.get("tools") == "claude"  # a Claude-only run (docs/release-1.md, section 2): no AWS review, no comparison
    claude = folder.exists("outputs/claude/model.json") and folder.exists("outputs/claude/requirements.json")
    if alone and not claude:
        raise Stop(Outcome.REFUSED, "this run has no Claude results to publish yet")
    if not alone and not folder.exists("outputs/requirements"):
        raise Stop(Outcome.REFUSED, "this run has no AWS Transform results to publish yet")
    done = claude and (state.get("claude") or {}).get("status") == "DONE"
    both = done and not alone
    reconciled = done and folder.exists("outputs/reconcile/rules.json") and (state.get("reconcile") or {}).get("status") == "DONE"
    to_reconciled = [["Reconciled review", "../reconciled/index.html"]] if reconciled else []
    cleaner = Cleaner(folder)
    pages: dict[str, str] = {}
    # the code pages are built with the reviews this copy has: a reconciled review only when it is in the copy
    source_pages = {f"code/{name}": text for name, text in code.pages(folder, code.REVIEWS_PUBLISHED, reconciled_page=reconciled).items()} if with_source else {}
    code_files = sorted(name[len("code/"):-len(".html")] for name in source_pages if name != "code/index.html")
    to_code = [["Source code", "../code/index.html"]] if source_pages else []

    def coded(data: dict[str, Any]) -> dict[str, Any]:
        data["source"]["code"] = "../code/" if source_pages else None
        data["source"]["code_files"] = code_files
        data["nav"] = data.get("nav", []) + to_code
        return data
    if not alone:
        aws = build.collect(folder)
        aws["nav"] = ([["Claude's review", "../claude/index.html"], ["AWS Transform and Claude compared", "../comparison/index.html"]] if both else []) + to_reconciled
        own = _aws_pages(folder)
        pages.update(own)
        aws["links"] = {key: href for key, href in AWS_LINKS.items() if f"aws/{href}" in own}  # AWS's own pages, in the copy
        pages["aws/index.html"] = _render(build.TEMPLATE, coded(aws), f"Business review: {aws['project']}")
    if claude:
        data = build.collect_claude(folder)
        data["nav"] = ([] if alone else [["AWS Transform's review", "../aws/index.html"]]) + ([["AWS Transform and Claude compared", "../comparison/index.html"]] if both else []) + to_reconciled
        analysis = paths(folder)["analysis"]
        data["links"] = {"pages": [["The plugin's own report", "plugin/REPORT.html", "REPORT.html"], ["The plugin's interactive map", "plugin/TOPOLOGY.html", "TOPOLOGY.html"]]
                         # the plugin's brief, when it was asked for (P2-16): Markdown as the plugin wrote it, beside its pages
                         + ([["The plugin's brief", f"plugin/{BRIEF}", BRIEF]] if (analysis / BRIEF).exists() else [])}
        pages["claude/index.html"] = _render(build.TEMPLATE, coded(data), f"Business review (Claude): {data['project']}")
        for name in PLUGIN_PAGES:
            if (analysis / name).exists():
                pages[f"claude/plugin/{name}"] = (analysis / name).read_text(errors="replace")
    if both:
        data = _retarget(compare.model(folder), {"../claude/report/index.html": "../claude/index.html", "../report/index.html": "../aws/index.html"})
        data["links"]["reconciled"] = "../reconciled/index.html" if reconciled else None
        page = _render(compare.TEMPLATE, data, f"AWS Transform and Claude compared: {data['project']}")
        pages["comparison/index.html"] = page.replace('href="../claude/report/index.html"', 'href="../claude/index.html"').replace('href="../report/index.html"', 'href="../aws/index.html"')
    if reconciled:
        from reframe.report import reconciled as reconciled_page
        data = _retarget(reconciled_page.collect_reconciled(folder), {"../claude/report/index.html": "../claude/index.html", "../report/index.html": "../aws/index.html"})
        pages["reconciled/index.html"] = _render(build.TEMPLATE, coded(data), f"Reconciled review: {data['project']}")
    designed = _design_pages(folder)
    pages.update(designed)
    pages.update(source_pages)
    snapshot = folder.load("snapshot.json") or {}
    plugin = (state.get("claude") or {}).get("plugin") or {}
    cards = [] if alone else [("aws/index.html", "AWS Transform's business review", "Business domains, functions, capabilities, requirements and business rules, from overview down to each requirement.")]
    if f"aws/{AWS_LINKS['catalog']}" in pages:
        cards.append((f"aws/{AWS_LINKS['catalog']}", "AWS Transform's own catalog", "The business-function catalog as AWS Transform wrote it."))
    if f"aws/{AWS_LINKS['coverage']}" in pages:
        cards.append((f"aws/{AWS_LINKS['coverage']}", "AWS Transform's own coverage report", "AWS Transform's specifications and how much of the code they cover, as it wrote them."))
    if claude:
        cards.append(("claude/index.html", "Claude's business review", "The code-modernization plugin's rule cards, with requirements generated by Reframe from them, in the same layout."))
    if both:
        cards.append(("comparison/index.html", "AWS Transform and Claude compared", "The numbers side by side, domains aligned by shared programs, rules by program, AI-paired rules, and what only one tool found."))
    if reconciled:
        cards.append(("reconciled/index.html", "Reconciled review", ("Every one of Claude's rules checked against the source code" if alone else
                      "Both assessments reconciled against the source code") + ": recommended rules with their evidence, recommended requirements, and one SME list."))
    if designed:
        cards.append(("design/index.html", "The design", "The modernized application: legacy and modern screens, journeys, the clickable prototype, a final "
                      "specification for every capability, and the AI-DLC package in Kiro, Claude Code and Spec Kit form."))
    if source_pages:
        cards.append(("code/index.html", "Source code", "Every source file in full, with the rules that cite it marked on the lines they cite, "
                      "and how much of each program's logic the rules explain."))
    rows = [("Source", snapshot.get("source") if str(snapshot.get("source", "")).startswith("http") else Path(str(snapshot.get("source") or "")).name),
            ("Commit", snapshot.get("commit") or "–"), ("Snapshot SHA-256", snapshot.get("sha256")), ("Files", snapshot.get("files")),
            *([] if alone else [("AWS Transform results", state.get("retrieved_at"))]), ("Claude assessment", (state.get("claude") or {}).get("finished_at") or "–"),
            ("Code-modernization plugin", f"{plugin.get('version')} at {str(plugin.get('commit', ''))[:12]}" if plugin else "–")]
    pages["index.html"] = INDEX.format(
        title=html.escape(f"Reframe: {state.get('project')}"), heading=html.escape(f"Assessment of {rows[0][1]}"),
        lead=("The source snapshot assessed by Claude's code-modernization plugin, for review in a browser." if alone else
              "The same source snapshot assessed by AWS Transform" + (" and by Claude's code-modernization plugin" if claude else "") + ", for review in a browser."),
        cards="".join(f'<a class="card" href="{href}"><h2>{html.escape(t)}</h2><p>{html.escape(d)}</p></a>' for href, t, d in cards),
        rows="".join(f"<tr><td>{html.escape(k)}</td><td>{html.escape(str(v))}</td></tr>" for k, v in rows), published=iso()[:10],
        footer="The assessment is model output: two runs can differ." if alone else "Both assessments are model output: two runs of either tool can differ.",
        removed="; local paths are removed" if alone else "; identifiers of the AWS account that ran it are removed")
    pages = {name: breadcrumb(name, text, pages) for name, text in pages.items()}
    # the source itself keeps its own words: a profile named "default" or "dev", e-mail addresses and IDs in the code are
    # the application's; the account, ARNs, S3 locations, local paths and keys are still removed (release review)
    source_cleaner = Cleaner(folder, generic=False, with_profile=False)
    cleaned = {name: (source_cleaner if name.startswith("code/") else cleaner).clean(text) for name, text in pages.items()}
    problems = [f"{name}: {', '.join(found)}" for name, text in cleaned.items()
                if (found := (source_cleaner if name.startswith("code/") else cleaner).left(text))]
    if problems:
        raise Stop(Outcome.REFUSED, "the cleaned copy still holds identifiers, so nothing was written: " + "; ".join(problems))
    target.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=target.parent) as scratch:
        staged = Path(scratch) / "copy"
        for name, text in cleaned.items():
            path = staged / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text)
        manifest = {"published_at": iso(), "run": folder.root.name, "project": state.get("project"), "source_sha256": snapshot.get("sha256"),
                    "commit": snapshot.get("commit"), "files": sorted(cleaned)}
        (staged / "manifest.json").write_text(json.dumps(manifest, indent=1) + "\n")
        for old in ("aws", "claude", "comparison", "reconciled", "design", "code", "index.html", "manifest.json"):
            existing = target / old
            if existing.is_dir():
                shutil.rmtree(existing)
            elif existing.exists():
                existing.unlink()
        for item in staged.iterdir():
            shutil.move(str(item), target / item.name)
    folder.event("published", files=len(cleaned), target=str(target))
    return manifest
