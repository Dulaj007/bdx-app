"""The checks of this repository: its pages, and (with --release) the downloads of its latest release. Standard library only."""

from __future__ import annotations

import json
import re
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGES = {".md", ".png"}
PRIVATE = {
    "an email address": re.compile(r"\b[\w.+-]+@(?!example\.)[\w-]+\.[a-z]{2,}\b", re.IGNORECASE),
    "a path with an account's name": re.compile(r"[A-Z]:\\Users\\(?!<|you\b|name\b)\w+", re.IGNORECASE),
    "a key": re.compile(r"\b(?:gh[pousr]_\w{20,}|github_pat_\w{20,}|AKIA[0-9A-Z]{16}|sk-[\w-]{20,})|-----BEGIN [A-Z ]*PRIVATE KEY"),
}
LINK = re.compile(r"\]\(([^)\s]+)\)|(?:src|href)=\"([^\"]+)\"")
IN_ZIP = {"BDX.exe", "README.txt", "commands.txt", "requirements.txt", "_internal"}
SHOWN = {"capture", "core", "play", "export/botkit"}  # where the files a built bot copies are: no other Python file of BDX may be readable
MOST_SHOWN = 20


def anchors(text: str) -> set[str]:
    """The anchors GitHub makes from a page's headings."""
    found: set[str] = set()
    for heading in re.findall(r"^#{1,6} +(.+)$", text, re.MULTILINE):
        words = re.sub(r"[^\w\- ]", "", re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", heading).lower()).strip()
        found.add(words.replace(" ", "-"))
    return found


def pages() -> list[str]:
    """What is wrong with the pages: a file that does not belong here, a private detail, a link or a picture that leads nowhere."""
    found: list[str] = []
    listed = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.splitlines()
    for name in listed:
        path = ROOT / name
        if not name.startswith(".github/") and path.suffix not in PAGES:
            found.append(f"{name}: only pages and pictures belong in this repository")
        if path.suffix != ".md":
            continue
        text = path.read_text(encoding="utf-8")
        found += [f"{name}: holds {what}" for what, pattern in PRIVATE.items() if pattern.search(text)]
        for link in (a or b for a, b in LINK.findall(text)):
            if re.match(r"[a-z]+:", link):
                continue
            target, _hash, anchor = link.partition("#")
            page = (path.parent / target).resolve() if target else path
            if not page.exists():
                found.append(f"{name}: {link} leads nowhere")
            elif anchor and page.suffix == ".md" and anchor not in anchors(page.read_text(encoding="utf-8")):
                found.append(f"{name}: {link} names a heading that is not there")
    newest = version()
    others = set(re.findall(r"bdx-(\d+\.\d+\.\d+)-windows", (ROOT / "README.md").read_text(encoding="utf-8"))) - {newest}
    return found + [f"README.md: offers {other}, but the newest version is {newest}" for other in sorted(others)]


def version() -> str:
    """The newest version in the changelog."""
    named = re.search(r"^## (\d+\.\d+\.\d+)", (ROOT / "CHANGELOG.md").read_text(encoding="utf-8"), re.MULTILINE)
    return named[1] if named else ""


def download(archive: Path, full: bool) -> list[str]:
    """What is wrong with a download: something missing, or a source file that should not be readable."""
    with zipfile.ZipFile(archive) as packed:
        broken, names = packed.testzip(), packed.namelist()
    found = [f"{archive.name}: {broken} is damaged"] if broken else []
    top = {name.split("/")[1] for name in names if name.count("/")}
    wanted = IN_ZIP | ({"packs"} if full else set())
    found += [f"{archive.name}: {name} is {'missing' if name in wanted else 'not expected'}" for name in sorted(top ^ wanted)]
    python = [name.split("/_internal/bdx/")[1] for name in names if "/_internal/bdx/" in name and name.endswith((".py", ".pyc"))]
    found += [f"{archive.name}: {name} is source code" for name in python if name.rpartition("/")[0] not in SHOWN]
    if len(python) > MOST_SHOWN:
        found.append(f"{archive.name}: {len(python)} Python files can be read, at most {MOST_SHOWN} are expected")
    return found


def release() -> list[str]:
    """What is wrong with the latest release: another version than the pages, other files than the two downloads, or a bad download."""
    told = json.loads(subprocess.run(["gh", "release", "view", "--json", "tagName,assets"], cwd=ROOT, capture_output=True, text=True, check=True).stdout)
    newest = version()
    found = [] if told["tagName"] == f"v{newest}" else [f"the latest release is {told['tagName']}, the changelog says {newest}"]
    wanted = {f"bdx-{newest}-windows.zip", f"bdx-{newest}-windows-full.zip"}
    has = {asset["name"] for asset in told["assets"]}
    found += [f"release: {name} is {'missing' if name in wanted else 'not one of the two downloads'}" for name in sorted(has ^ wanted)]
    with tempfile.TemporaryDirectory() as folder:
        subprocess.run(["gh", "release", "download", told["tagName"], "--dir", folder, "--pattern", "*.zip"], cwd=ROOT, check=True)
        for archive in sorted(Path(folder).glob("*.zip")):
            found += download(archive, "-full" in archive.name)
    return found


if __name__ == "__main__":
    problems = pages() + (release() if "--release" in sys.argv else [])
    sys.stdout.write("\n".join(problems or ["Everything is as it should be."]) + "\n")
    sys.exit(1 if problems else 0)
