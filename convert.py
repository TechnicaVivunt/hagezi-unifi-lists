#!/usr/bin/env python3
"""Convert HaGeZi domain lists into UniFi Network List files."""
import os
import pathlib
import re

SRC = pathlib.Path("upstream/wildcard")
MAX_ENTRIES = 100_000  # UniFi limit per Network List
OUT = pathlib.Path("out")

# Hostname labels: letters, digits, inner hyphens. The TLD must start with a letter.
DOMAIN = re.compile(
    r"(?=.{4,253}$)(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z][a-z0-9-]{0,61}[a-z0-9]"
)


def clean(text):
    good, dropped = set(), 0
    for line in text.splitlines():
        d = line.strip().lower().removeprefix("*.").rstrip(".")
        if not d or d.startswith(("#", "!")):
            continue
        # UniFi is reported to reject "--" (which includes punycode xn--)
        if DOMAIN.fullmatch(d) and "--" not in d:
            good.add(d)
        else:
            dropped += 1
    return sorted(good), dropped


def main():
    suffix = "-onlydomains.txt"
    names = sorted(f.name.removesuffix(suffix) for f in SRC.glob(f"*{suffix}"))
    if not names:
        raise SystemExit("No lists found, keeping previous output")
    OUT.mkdir(exist_ok=True)
    repo = os.environ.get("GITHUB_REPOSITORY", "YOUR_USER/YOUR_REPO")
    raw = f"https://raw.githubusercontent.com/{repo}/lists"
    index = ["# UniFi lists", "", "| List | Domains | URLs |", "|---|---|---|"]
    for name in names:
        domains, dropped = clean((SRC / f"{name}{suffix}").read_text(encoding="utf-8"))
        if not domains:  # e.g. TLD-only lists, which have no full domains
            print(f"{name}: skipped, no usable domains")
            continue
        parts = [domains[i:i + MAX_ENTRIES] for i in range(0, len(domains), MAX_ENTRIES)]
        links = []
        for i, part in enumerate(parts, 1):
            file = f"{name}-{i}.txt" if len(parts) > 1 else f"{name}.txt"
            (OUT / file).write_text("\n".join(part) + "\n")
            links.append(f"[{file}]({raw}/{file})")
        index.append(f"| {name} | {len(domains):,} | {' '.join(links)} |")
        print(f"{name}: {len(domains)} domains, {len(parts)} file(s), {dropped} dropped")
    (OUT / "README.md").write_text("\n".join(index) + "\n")


if __name__ == "__main__":
    main()
