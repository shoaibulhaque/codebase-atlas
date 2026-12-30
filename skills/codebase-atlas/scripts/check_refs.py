#!/usr/bin/env python3
"""Check the code references and web links in Codebase Atlas output.

Usage: python3 -I check_refs.py --repo <repo> [--offline] <file or folder>...

Errors (exit code 1): a cited file, line or symbol is missing, or a page or local file does not exist.
Notes: the symbol is in the file but not on the cited line. Read the line and confirm it.
Unconfirmed: a site refused or timed out, or a #section is not in the page's HTML.
"""
import argparse
import re
import subprocess
import sys
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from html import unescape
from pathlib import Path
from urllib.parse import unquote, urldefrag

LINK = re.compile(r"\[((?:[^\[\]]|\[[^\]]*\])*)\]\(<?((?:[^()\s<>]|\([^()\s]*\))+)>?(?:\s+\"[^\"]*\")?\)")
LOCAL_REF = re.compile(r"`([\w.@+\-/]+\.[A-Za-z]\w*):(\d+)(?:-(\d+))?`")
PERMALINK = re.compile(r"/(?:-/)?(blob|tree)/([0-9a-f]{7,40})(?:/([^?#]*))?(?:\?[^#]*)?(?:#L(\d+)(?:-L?(\d+))?)?$")
FENCE = re.compile(r"^(```|~~~).*?^\1[ \t]*$", re.M | re.S)
IDENTIFIER = re.compile(r"`([A-Za-z_$][\w$]*)(?:\(\))?`")


def git(repo, *args):
    run = subprocess.run(["git", "-C", str(repo), *args], capture_output=True)
    return run.stdout.decode("utf-8", "replace") if run.returncode == 0 else None


def repo_slug(repo):
    """owner/name from the origin remote, or None when there is no usable remote."""
    url = (git(repo, "remote", "get-url", "origin") or "").strip()
    match = re.search(r"[:/]([^:/]+/[^/]+?)(?:\.git)?/?$", url) if "://" in url or "@" in url else None
    return match.group(1) if match else None


class Checker:
    def __init__(self, repo):
        self.repo = Path(repo)
        self.slug = repo_slug(repo)
        self.errors, self.notes, self.unconfirmed = [], [], []
        self.code_refs = 0
        self.web = {}  # url -> places that cite it

    def check_code(self, where, revision, path, start, end, label):
        self.code_refs += 1
        path = unquote(path or "").strip("/")
        kind = (git(self.repo, "cat-file", "-t", f"{revision}:{path}") or "").strip()
        if not kind:
            if git(self.repo, "cat-file", "-t", revision) is None:
                self.errors.append(f"{where}: commit {revision[:10]} is not in the repo")
            else:
                self.errors.append(f"{where}: {path} does not exist at {revision[:10]}")
            return
        if kind != "blob":
            return
        text = git(self.repo, "show", f"{revision}:{path}") or ""
        lines = text.splitlines()
        first, last = int(start or 0), int(end or start or 0)
        if start and not 1 <= first <= last <= len(lines):
            self.errors.append(f"{where}: {path} has {len(lines)} lines, but {start}{'-' + end if end else ''} is cited")
            return
        for symbol in IDENTIFIER.findall(label):
            word = re.compile(rf"(?<![\w$]){re.escape(symbol)}(?![\w$])")
            if not word.search(text) and symbol not in path:
                self.errors.append(f"{where}: `{symbol}` is not in {path}")
            elif start and not word.search("\n".join(lines[first - 1:last])):
                self.notes.append(f"{where}: `{symbol}` is not on {path}:{first}, which reads: {lines[first - 1].strip()[:90]}")

    def check_file(self, file):
        raw = file.read_text(encoding="utf-8")
        # Blank out code blocks but keep line numbers.
        text = FENCE.sub(lambda m: "\n" * m.group().count("\n"), raw)
        for match in LINK.finditer(text):
            where = f"{file}:{text.count(chr(10), 0, match.start()) + 1}"
            label, target = match.groups()
            if target.startswith(("http://", "https://")):
                link = PERMALINK.search(target)
                if link and self.slug and f"/{self.slug}/".lower() in target.lower():
                    _, revision, path, start, end = link.groups()
                    self.check_code(where, revision, path, start, end, label)
                else:
                    self.web.setdefault(target, []).append(where)
            elif not re.match(r"[a-z][a-z0-9+.-]*:|#", target, re.I):
                local = unquote(target.split("#")[0])
                if not (file.parent / local).exists():
                    self.errors.append(f"{where}: {target} does not exist")
        for match in LOCAL_REF.finditer(text):
            where = f"{file}:{text.count(chr(10), 0, match.start()) + 1}"
            self.check_code(where, "HEAD", match.group(1), match.group(2), match.group(3), "")

    def check_web(self):
        with ThreadPoolExecutor(16) as pool:
            for url, (state, reason) in zip(self.web, pool.map(fetch, self.web)):
                if state != "ok":
                    target = self.errors if state == "error" else self.unconfirmed
                    target.append(f"{self.web[url][0]}: {url} {reason}")


class Redirects(urllib.request.HTTPRedirectHandler):
    """Python before 3.11 does not follow HTTP 308."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return super().redirect_request(req, fp, 301 if code == 308 else code, msg, headers, newurl)

    http_error_308 = urllib.request.HTTPRedirectHandler.http_error_302


OPENER = urllib.request.build_opener(Redirects)


def fetch(url):
    page, section = urldefrag(url)
    request = urllib.request.Request(page, headers={"User-Agent": "Mozilla/5.0 (link checker)"})
    try:
        with OPENER.open(request, timeout=15) as response:
            body = response.read(5_000_000).decode("utf-8", "replace")
    except urllib.error.HTTPError as error:
        return ("error" if error.code in (404, 410) else "unconfirmed"), f"returned HTTP {error.code}"
    except (OSError, ValueError) as error:
        return "unconfirmed", f"could not be opened ({error})"
    names = {unescape(n) for n in re.findall(r"""\b(?:id|name)\s*=\s*["']?([^"'\s>]+)""", body)}
    if section and not {section, unquote(section)} & names:
        return "unconfirmed", "opens, but its #section is not in the HTML"
    return "ok", ""


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--repo", required=True, help="the git repository that the files describe")
    parser.add_argument("--offline", action="store_true", help="skip web links")
    parser.add_argument("paths", nargs="+", type=Path)
    args = parser.parse_args()
    if git(args.repo, "rev-parse", "HEAD") is None:
        parser.error(f"{args.repo} is not a git repository with commits")

    files = []
    for path in args.paths:
        if path.is_dir():
            files += sorted(f for f in path.rglob("*.md") if f.name != "notes.md")
        elif path.is_file():
            files.append(path)
        else:
            parser.error(f"{path} does not exist")
    if not files:
        parser.error("no Markdown files found")

    checker = Checker(args.repo)
    for file in files:
        checker.check_file(file)
    if not args.offline:
        checker.check_web()

    for title, items in (("ERROR", checker.errors), ("NOTE", checker.notes), ("UNCONFIRMED", checker.unconfirmed)):
        for item in items:
            print(f"{title} {item}")
    web = "skipped" if args.offline else len(checker.web)
    print(f"{len(files)} files, {checker.code_refs} code references, web links: {web}. "
          f"{len(checker.errors)} errors, {len(checker.notes)} notes, {len(checker.unconfirmed)} unconfirmed.")
    return 1 if checker.errors else 0


if __name__ == "__main__":
    sys.exit(main())
