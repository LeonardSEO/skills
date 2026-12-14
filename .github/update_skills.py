"""Refresh the GitHub snapshots pinned in the README. Never run upstream code."""
from pathlib import Path
import re
import shutil
import subprocess
import tempfile


SOURCE = re.compile(
    r"^\| \[([a-z0-9-]+)\]\(\1/SKILL.md\) .*?\("
    r"(https://github.com/([\w-]+/[\w.-]+)/tree/([a-f0-9]{40})(/[\w./-]+)?)\) \|$",
    re.MULTILINE,
)


def git(*args):
    return subprocess.check_output(["git", *args], text=True).strip()


def checkout(path, repo, revision):
    git("init", "--quiet", path)
    git("-C", path, "fetch", "--quiet", "--depth=1", "--no-tags",
        f"https://github.com/{repo}.git", revision)
    git("-C", path, "checkout", "--quiet", "--detach", "FETCH_HEAD")
    return git("-C", path, "rev-parse", "HEAD")


def copy_file(source, dest):
    if source.resolve() != source.absolute():
        raise ValueError(f"Refusing a linked file: {source}")
    shutil.copy(source, dest)


def bundle_references(root, dest):
    """Keep the Matt Pocock skills usable without installing their dependencies."""
    refs = dest / "references"
    refs.mkdir(exist_ok=True)
    deps = ["productivity/grilling", "engineering/domain-modeling"]
    if dest.name == "improve-codebase-architecture":
        deps.append("engineering/codebase-design")
    for dep in deps:
        source = root / "skills" / dep
        copy_file(source / "SKILL.md", refs / (source.name + ".md"))
        for file in source.glob("*.md"):
            if file.name != "SKILL.md":
                copy_file(file, refs)

    skill = dest / "SKILL.md"
    text = skill.read_text().replace('Call the Skill tool with "codebase-design"',
                                     "Read [Codebase Design](references/codebase-design.md)")
    text = re.sub(
        '[Cc]all the Skill tool twice, for "grilling" and "domain-modeling"',
        lambda m: ("Read" if m[0][0].isupper() else "read") +
        " and follow both [Grilling](references/grilling.md) and [Domain Modeling](references/domain-modeling.md)",
        text,
    )
    if "Skill tool" in text:
        raise ValueError(f"{dest.name}: review changed dependency instructions")
    skill.write_text(text)


def snapshot(root, subdir, dest):
    name = dest.name
    source = root / subdir
    if ".." in subdir.parts or source.resolve() != source.absolute():
        raise ValueError(f"{name}: invalid source path")
    shutil.copytree(source, dest, symlinks=True, ignore=shutil.ignore_patterns(".git", ".DS_Store"))
    if any(p.is_symlink() for p in dest.rglob("*")) or list(dest.glob("*/**/SKILL.md")):
        raise ValueError(f"{name}: unexpected link or nested skill")

    if name == "vercel-react-best-practices":
        if not re.search(r"^license: MIT$", (dest / "SKILL.md").read_text(), re.MULTILINE):
            raise ValueError(f"{name}: check upstream license")
        copy_file(Path(name) / "LICENSE", dest)
    elif not list(dest.glob("LICENSE*")):
        license_file = root / "LICENSE"
        if name in ("create-verification-skill", "thermo-nuclear-code-quality-review"):
            license_file = source.parent.parent / "LICENSE"
        copy_file(license_file, dest)
    if name == "ux-clarity":
        # The standalone repository documents a different installation process.
        copy_file(Path(name) / "README.md", dest)
    if name == "apple-design":
        copy_file(root / "NOTICE.md", dest)
    if name == "unslop":
        copy_file(Path(name) / "ATTRIBUTION.md", dest)
    if name in ("grill-with-docs", "improve-codebase-architecture"):
        bundle_references(root, dest)

    entry = (dest / "SKILL.md").read_text()
    header = entry.split("---", 2)
    if len(header) != 3 or header[0] or not re.search(rf"^name: {re.escape(name)}$", header[1], re.MULTILINE):
        raise ValueError(f"{name}: upstream renamed the skill")


def same(left, right):
    result = subprocess.run(["git", "diff", "--no-index", "--quiet", "--", left, right])
    if result.returncode not in (0, 1):
        result.check_returncode()
    return result.returncode == 0


def update(temp):
    readme = Path("README.md")
    catalog = readme.read_text()
    entries = list(SOURCE.finditer(catalog))
    names = [entry[1] for entry in entries]
    expected = {p.parent.name for p in Path(".").glob("*/SKILL.md")} - {"humanize-writing"}
    if not names or sorted(names) != sorted(expected):
        raise ValueError("Check missing or duplicate pinned sources in README.md")

    revisions = {}
    changes = []
    for entry in entries:
        name, url, repo, pin, suffix = entry.groups()
        root = temp / "latest" / repo
        if repo not in revisions:
            revisions[repo] = checkout(root, repo, "HEAD")
        head = revisions[repo]
        if head == pin:
            continue

        subdir = Path((suffix or "").removeprefix("/"))
        dest = temp / "new" / name
        snapshot(root, subdir, dest)
        current = Path(name)
        if same(current, dest):
            continue  # An unrelated upstream commit must not create a PR.

        original = temp / "original" / repo / pin
        if not original.exists():
            checkout(original, repo, pin)
        baseline = temp / "old" / name
        snapshot(original, subdir, baseline)
        if not same(current, baseline):
            raise ValueError(f"{name}: local edits need manual reconciliation")
        licenses = {p.name for p in current.glob("LICENSE*")} | {p.name for p in dest.glob("LICENSE*")}
        if any(not same(current / f, dest / f) for f in licenses):
            raise ValueError(f"{name}: review the changed license before importing")

        new_url = url.replace(pin, head)
        if name in ("unslop", "vercel-react-best-practices"):
            notice = dest / ("ATTRIBUTION.md" if name == "unslop" else "LICENSE")
            notice.write_text(notice.read_text().replace(url, new_url))
        catalog = catalog.replace(url + ")", new_url + ")")
        changes.append((current, dest))
        print(f"- [{name}](https://github.com/{repo}/compare/{pin}...{head})")

    for current, dest in changes:
        shutil.rmtree(current)
        shutil.copytree(dest, current)
    if changes:
        readme.write_text(catalog)


if __name__ == "__main__":
    if git("status", "--porcelain", "--ignored"):
        raise SystemExit("Run in a clean checkout")
    with tempfile.TemporaryDirectory() as directory:
        update(Path(directory).resolve())
