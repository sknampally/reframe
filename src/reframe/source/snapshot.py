"""Stage 1: the source snapshot (specification section 4, stage 1).

| Source                         | Snapshot                                                                   |
|--------------------------------|----------------------------------------------------------------------------|
| a local Git checkout           | git archive of the commit (--ref, default HEAD): only committed files       |
| a local folder, not Git        | a ZIP of every file, in name order with fixed timestamps (same files, same bytes) |
| a local ZIP file               | the file itself, after checking it                                          |
| a GitHub (or other Git) URL    | cloned into the run folder at --ref, then git archive of that commit       |
| s3://bucket/key.zip            | the object, read with the run's AWS sign-in, after checking it              |
| s3://bucket/prefix/            | every object under the prefix, read with the run's AWS sign-in, then zipped as a folder is |

An S3 source is for code a client has put in a bucket (the owner's decision, 3 December 2026): the run's profile must be
able to read it; the bucket may be in another account. It is read once, into the run folder, and is never written to.

Every archive is checked the same way before it is used: it opens, has no absolute or ".." paths and no
links, and unpacks to at most 2 GB. Then the package check (reframe.source.package_check, MP-03) records what AWS
Transform will make of it in package-check.json, before anything is uploaded, and the stack profile
(reframe.source.profile, L1-01) what the codebase is, in stack-profile.json.
"""

from __future__ import annotations

import hashlib
import os
import re
import shutil
import stat
import zipfile
from pathlib import Path, PurePosixPath
from typing import Any

from reframe.core.errors import Outcome, Stop
from reframe.core.runfolder import RunFolder
from reframe.core.shell import Runner, base_environment, run_subprocess

URL = re.compile(r"^(https?|ssh|git)://|^git@")
S3 = re.compile(r"^s3://(?P<bucket>[a-z0-9][a-z0-9.\-]{1,61}[a-z0-9])(?:/(?P<key>.*))?$")
MAX_UNPACKED = 2 * 1024 ** 3
MAX_MEMBERS = 200_000
SKIPPED = frozenset({".git", ".DS_Store", "__MACOSX", ".svn", ".hg", "Thumbs.db"})
FIXED_TIME = (1980, 1, 1, 0, 0, 0)


def kind(source: str) -> str:
    if URL.match(source):
        return "git-url"
    if source.startswith("s3://"):
        if not S3.match(source):
            raise Stop(Outcome.REFUSED, f"the source {source!r} is not an S3 location: use s3://<bucket>/<key>.zip or s3://<bucket>/<prefix>/")
        return "s3"
    path = Path(source).expanduser()
    if path.is_file():
        return "zip"
    if path.is_dir():
        return "folder"
    raise Stop(Outcome.REFUSED, f"the source {source!r} is not a folder, a ZIP file, an S3 location or a Git URL")


def from_s3(aws: Any, source: str, archive: Path, scratch: Path) -> str:
    """An S3 source into the run's archive: a ZIP object as it is, or every object under a prefix zipped as a folder is.
    Returns the snapshot's form. Nothing is written to the bucket."""
    m = S3.match(source)
    assert m is not None
    bucket, key = m["bucket"], m["key"] or ""
    if key.lower().endswith(".zip"):
        aws.read("s3api", "get-object", "--bucket", bucket, "--key", key, str(archive), timeout=1800)
        return "s3-zip"
    prefix = key if not key or key.endswith("/") else key + "/"
    if scratch.exists():
        shutil.rmtree(scratch)
    scratch.mkdir(parents=True, mode=0o700)
    aws.read("s3", "cp", f"s3://{bucket}/{prefix}", str(scratch), "--recursive", "--only-show-errors", timeout=3600)
    try:
        if not any(p.is_file() for p in scratch.rglob("*")):
            raise Stop(Outcome.REFUSED, f"there are no files under {source}; give the prefix that holds the source, or the ZIP's key")
        zip_folder(scratch, archive)
    finally:
        shutil.rmtree(scratch, ignore_errors=True)
    return "s3-folder"


def sha256_hex(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _git(runner: Runner, *arguments: str, timeout: float = 600) -> str:
    result = runner(["git", *arguments], base_environment(), timeout, None)
    if result.returncode != 0:
        verb = arguments[2] if arguments[0] == "-C" else arguments[0]
        raise Stop(Outcome.REFUSED, f"git {verb} failed: {result.stderr.strip()[:300]}")
    return result.stdout


def is_git_toplevel(path: Path, runner: Runner) -> bool:
    result = runner(["git", "-C", str(path), "rev-parse", "--show-toplevel"], base_environment(), 60, None)
    return result.returncode == 0 and Path(result.stdout.strip()).resolve() == path.resolve()


def check_archive(path: Path) -> int:
    """Refuse an archive that does not open, escapes its folder, holds links, or unpacks too large. Returns the file count."""
    try:
        with zipfile.ZipFile(path) as archive:
            members = archive.infolist()
            if len(members) > MAX_MEMBERS:
                raise Stop(Outcome.REFUSED, f"the archive holds more than {MAX_MEMBERS} entries")
            total, files = 0, 0
            for member in members:
                name = PurePosixPath(member.filename.replace("\\", "/"))
                if name.is_absolute() or ".." in name.parts or re.match(r"^[A-Za-z]:", member.filename):
                    raise Stop(Outcome.REFUSED, f"the archive has an unsafe path: {member.filename[:120]}")
                if stat.S_ISLNK(member.external_attr >> 16):
                    raise Stop(Outcome.REFUSED, f"the archive holds a link: {member.filename[:120]}")
                total += member.file_size
                files += 0 if member.is_dir() else 1
            if total > MAX_UNPACKED:
                raise Stop(Outcome.REFUSED, "the archive unpacks to more than 2 GB")
            if files == 0:
                raise Stop(Outcome.REFUSED, "the archive holds no files")
            return files
    except zipfile.BadZipFile:
        raise Stop(Outcome.REFUSED, f"{path.name} is not a ZIP file that can be opened") from None


def zip_folder(source: Path, target: Path) -> int:
    """A ZIP of every regular file under source, in name order with fixed timestamps; links and tool folders are left out."""
    paths = []
    for root, folders, names in os.walk(source, followlinks=False):
        folders[:] = sorted(f for f in folders if f not in SKIPPED and not (Path(root) / f).is_symlink())
        for name in sorted(names):
            path = Path(root) / name
            if name in SKIPPED or path.is_symlink() or not path.is_file():
                continue
            paths.append(path)
    paths.sort(key=lambda p: p.relative_to(source).as_posix())
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as archive:
        for path in paths:
            info = zipfile.ZipInfo(path.relative_to(source).as_posix(), FIXED_TIME)
            info.external_attr = 0o644 << 16
            info.compress_type = zipfile.ZIP_DEFLATED
            archive.writestr(info, path.read_bytes())
    return len(paths)


def take(folder: RunFolder, source: str, ref: str | None, runner: Runner = run_subprocess, aws: Any = None) -> dict[str, Any]:
    recorded = folder.load("snapshot.json")
    if recorded is not None:
        if (recorded["source"], recorded.get("ref")) != (source, ref):
            raise Stop(Outcome.REFUSED, "this run's snapshot is of another source; start a new run for a different source")
        return recorded
    form = kind(source)
    archive = folder.path("source/archive.zip")
    archive.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    commit = None
    if form == "git-url":
        target = folder.path("source/repo")
        if not (target / ".git").exists():
            _git(runner, "clone", "--quiet", "--no-checkout", source, str(target), timeout=3600)
        if ref:
            _git(runner, "-C", str(target), "fetch", "--quiet", "origin", ref, timeout=3600)
        commit = _git(runner, "-C", str(target), "rev-parse", "--verify", f"{'FETCH_HEAD' if ref else 'HEAD'}^{{commit}}").strip()
        _git(runner, "-C", str(target), "archive", "--format=zip", "-o", str(archive), commit)
    elif form == "s3":
        if ref:
            raise Stop(Outcome.REFUSED, "--ref needs a Git checkout or URL, not an S3 location")
        if aws is None:
            raise Stop(Outcome.REFUSED, "an S3 source is read with the run's AWS sign-in: give --profile")
        form = from_s3(aws, source, archive, folder.path("source/s3"))
    elif form == "folder" and is_git_toplevel(Path(source).expanduser(), runner):
        checkout = str(Path(source).expanduser())
        commit = _git(runner, "-C", checkout, "rev-parse", "--verify", f"{ref or 'HEAD'}^{{commit}}").strip()
        _git(runner, "-C", checkout, "archive", "--format=zip", "-o", str(archive), commit)
    elif form == "folder":
        if ref:
            raise Stop(Outcome.REFUSED, "--ref needs a Git checkout or URL; this folder is not a Git checkout")
        zip_folder(Path(source).expanduser(), archive)
        form = "plain-folder"
    else:
        if ref:
            raise Stop(Outcome.REFUSED, "--ref needs a Git checkout or URL, not a ZIP file")
        shutil.copyfile(Path(source).expanduser(), archive)
    archive.chmod(0o600)
    files = check_archive(archive)
    from reframe.source import package_check
    checked = package_check.check_archive(archive)  # what AWS Transform will make of it (MP-03); the archive is not changed
    folder.save(package_check.FILE, checked)
    folder.event("package_checked", files=checked["files"], unnamed=checked["unnamed"]["count"], disagree=checked["disagree_count"],
                 binary=checked["binary_count"], encodings=",".join(checked["encodings"]))
    from reframe.source import profile
    stack = profile.profile_archive(archive, folder.state.get("legacy"))  # what the codebase is (L1-01), with no model
    folder.save(profile.FILE, stack)
    folder.event("stack_profiled", family=stack["family"], found=stack["found"], told=stack.get("told") or "")
    data = archive.read_bytes()
    record: dict[str, Any] = {"source": source, "ref": ref, "form": form, "commit": commit, "files": files, "sha256": sha256_hex(data),
              "bytes": len(data), "archive": "source/archive.zip"}
    folder.save("snapshot.json", record)
    folder.event("snapshot", form=form, commit=(commit or "")[:12], files=files, sha256=record["sha256"][:16], bytes=len(data))
    return record


def archive_bytes(folder: RunFolder, record: dict[str, Any]) -> bytes:
    data = folder.path(record["archive"]).read_bytes()
    if sha256_hex(data) != record["sha256"]:
        raise Stop(Outcome.REFUSED, "the stored snapshot archive no longer matches its recorded SHA-256")
    return data
