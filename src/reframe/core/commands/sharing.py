"""`reframe publish` and `reframe reports` (docs/sharing.md)."""

from __future__ import annotations

import sys
from pathlib import Path

from reframe.core import commands
from reframe.core.errors import NotSent, Outcome, Stop
from reframe.core.runfolder import RunFolder, iso


def publish(args) -> int:
    from reframe.report.publish import publish as make
    try:
        folder = commands.find_run(args.run)
        source = bool(getattr(args, "with_source", False))
        to = getattr(args, "to", None) or default_folder(folder)
        opening = bool(getattr(args, "open", False))
        if opening and to in ("aws", "pages"):
            raise Stop(Outcome.REFUSED, "--open opens a copy written to a folder; for the bucket, reframe reports open <project> opens the "
                                        "latest copy with your AWS sign-in")
        if to == "pages":
            return _publish_pages(folder, getattr(args, "repo", None), source)
        if to != "aws":
            manifest = make(folder, Path(to).expanduser().resolve(), source)
            target = Path(to).expanduser()
            index = target.resolve() / "index.html"
            commands.say(f"Published {len(manifest['files'])} pages to {target}" + ("; opening index.html.\n" if opening else "; open index.html there.\n"))
            from reframe.core import ui
            from reframe.report.publish import protected_warning
            if warning := protected_warning(target):
                ui.warn(warning)
            if opening:
                from reframe.report.store import open_in_browser
                open_in_browser(index)
            return 0
        import tempfile
        from reframe.report.store import Store, signed_in
        store = Store(signed_in(getattr(args, "profile", None), getattr(args, "region", None)))
        with tempfile.TemporaryDirectory() as scratch:
            copy = Path(scratch) / "copy"
            manifest = make(folder, copy, source)
            prefix = store.upload(copy, str(manifest["project"]), str(manifest["run"]), folder)
    except Stop as stop:
        return commands._fail(stop)
    except NotSent as error:
        return commands._fail(Stop(Outcome.WAITING_SIGNIN, f"{error}. Sign in with aws sso login, then run it again"))
    what = {"source/": "the snapshot both tools read", "results/": "what AWS Transform and Claude's plugin wrote",
            "reports/": f"{len(manifest['files'])} pages, cleaned, with report.zip"}
    commands.say(f"Published the run to the private Reframe bucket in your AWS account, under {prefix}:\n"
        + "".join(f"  {prefix}{key:<10} {what[key]}\n" for key in ("source/", "results/", "reports/") if key in store.sent)
        + f"Anyone who can sign in to the account and read the bucket can now:\n"
        f"  open the project's latest report:  reframe reports open {manifest['project']}\n"
        f"  save this one in a folder:         reframe reports download {prefix.rstrip('/')} --to <folder>\n"
        f"  without Reframe:                   download {prefix}reports/report.zip from the bucket in the S3 console\n")
    return 0


def default_folder(folder: RunFolder) -> str:
    """Where a copy goes when --to is not given: ~/reframe-reports/<project>, outside the folders macOS keeps private, so
    the browser opens every page the index links to."""
    return str(Path("~/reframe-reports") / str(folder.state.get("project") or folder.root.parent.name))


def _publish_pages(folder: RunFolder, repo: str | None, source: bool = False) -> int:
    """S-16 (docs/release-1.md, section 3): the cleaned copy on the repository's gh-pages branch, after a typed yes."""
    import tempfile
    from reframe.report.pages import Pages
    from reframe.report.publish import publish as make
    if not repo:
        raise Stop(Outcome.REFUSED, "say which repository: reframe publish --to pages --repo <owner>/<name>")
    if not sys.stdin.isatty():
        raise Stop(Outcome.REFUSED, "publishing to GitHub Pages makes a public site, so it asks you first and needs a terminal")
    pages = Pages(repo)
    pages.signed_in()
    with tempfile.TemporaryDirectory() as scratch:
        copy = Path(scratch) / "copy"
        manifest = make(folder, copy, source)
        project, run = str(manifest["project"]), str(manifest["run"])
        commands.say(pages.warning(project, run))
        if source:
            commands.say("The site includes every source file of the snapshot, in full (--with-source).\n")
        if commands._prompt("Type yes to publish this public site, or anything else to stop: ").strip() != "yes":
            commands.say("Nothing was published.\n")
            return 0
        address = pages.push(copy, project, run)
    folder.merge("pages", repo=repo, address=address, published_at=iso())
    folder.event("published_pages", repo=repo, address=address, files=len(manifest["files"]))
    commands.say(f"Published {len(manifest['files'])} pages to the gh-pages branch of {repo}. It is public at:\n  {address}\n"
        "GitHub can take a minute or two to build the site the first time.\n")
    return 0


def reports(args) -> int:
    from reframe.core import ui
    from reframe.report.store import Store, open_in_browser, signed_in
    try:
        store = Store(signed_in(args.profile, args.region))
        if args.action in ("open", "download"):
            if not args.path:
                raise Stop(Outcome.REFUSED, f"name the report: reframe reports {args.action} <project>, for its latest run, or "
                                            "<project>/<run>; reframe reports lists them")
            if args.action == "download" and not args.to:
                raise Stop(Outcome.REFUSED, "say where to save it: reframe reports download <project> --to <folder>")
            path = store.resolve(args.path, args.run)
            if args.action == "open":
                page = store.download(path)
                commands.say(f"Downloaded {path} with your AWS sign-in to {page.parent}\n")
                open_in_browser(page)
                return 0
            from reframe.report.publish import protected_warning
            target = Path(args.to).expanduser()
            page = store.download(path, target.resolve())
            commands.say(f"Downloaded {path} with your AWS sign-in to {target}; open index.html there.\n")
            if warning := protected_warning(target):
                ui.warn(warning)
            return 0
        if args.action == "teardown":
            if not sys.stdin.isatty():
                raise Stop(Outcome.REFUSED, "reframe reports teardown asks for consent, so it needs a terminal")
            store.teardown(commands._prompt, commands.say)
            return 0
        found = store.reports()
    except Stop as stop:
        return commands._fail(stop)
    except NotSent as error:
        return commands._fail(Stop(Outcome.WAITING_SIGNIN, f"{error}. Sign in with aws sso login, then run it again"))
    if not found:
        commands.say("No reports are published to AWS yet. Publish one with: reframe publish --run <id> --to aws\n")
        return 0
    ui.section(f"Reports in {store.reading_bucket()}")
    ui.table(("Report", "Project", "Commit", "Published"), [(r["path"], str(r["project"]), str(r["commit"] or "")[:12], str(r["published_at"])[:16])
                                                           for r in found], ("bold", None, "dim", "dim"))
    ui.hint("Open one with: reframe reports open <project> (its latest run) or <project>/<run>   ·   save one: reframe reports download <project> --to <folder>")
    return 0
