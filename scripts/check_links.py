#!/usr/bin/env python3
"""Verifica i link relativi (e le ancore) nei file Markdown del repository.

Ignora i link esterni (http/https/mailto) e il contenuto dei blocchi di codice.
Uso: python scripts/check_links.py [CARTELLA ...]   (default: radice del repository)
Exit code 1 se trova link rotti.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
SKIP_DIRS = {".git", ".venv", "venv", "node_modules", ".pytest_cache", "__pycache__"}
LINK_RE = re.compile(r"!?\[(?:[^\[\]]|\[[^\]]*\])*\]\(\s*<?([^)\s>]+)>?(?:\s+\"[^\"]*\")?\s*\)")
FENCE_RE = re.compile(r"^\s*(```|~~~)")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")


def slugify(text: str) -> str:
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"<[^>]+>", "", text)
    text = text.replace("`", "").strip().lower()
    text = re.sub(r"[^\w\- ]", "", text)
    return text.replace(" ", "-")


def strip_code(lines: list[str]) -> list[str]:
    out, in_fence = [], False
    for line in lines:
        if FENCE_RE.match(line):
            in_fence = not in_fence
            out.append("")
            continue
        out.append("" if in_fence else re.sub(r"`[^`]*`", "", line))
    return out


def anchors_of(path: Path, cache: dict[Path, set[str]]) -> set[str]:
    if path not in cache:
        seen: dict[str, int] = {}
        result: set[str] = set()
        lines = path.read_text(encoding="utf-8").splitlines()
        in_fence = False
        for line in lines:
            if FENCE_RE.match(line):
                in_fence = not in_fence
                continue
            if in_fence:
                continue
            m = HEADING_RE.match(line)
            if not m:
                continue
            slug = slugify(m.group(2))
            n = seen.get(slug, 0)
            seen[slug] = n + 1
            result.add(slug if n == 0 else f"{slug}-{n}")
        cache[path] = result
    return cache[path]


def check(root: Path) -> list[str]:
    errors: list[str] = []
    cache: dict[Path, set[str]] = {}
    for md in sorted(root.rglob("*.md")):
        if any(part in SKIP_DIRS for part in md.relative_to(root).parts):
            continue
        lines = strip_code(md.read_text(encoding="utf-8").splitlines())
        for lineno, line in enumerate(lines, 1):
            for target in LINK_RE.findall(line):
                if re.match(r"^[a-z][a-z0-9+.-]*:", target, re.I):
                    continue
                target = unquote(target)
                file_part, _, anchor = target.partition("#")
                dest = md if not file_part else (md.parent / file_part).resolve()
                where = f"{md.relative_to(root)}:{lineno}"
                if not dest.exists():
                    errors.append(f"{where}: file inesistente -> {target}")
                    continue
                if anchor and dest.is_file() and dest.suffix == ".md":
                    if anchor.lower() not in anchors_of(dest, cache):
                        errors.append(f"{where}: ancora inesistente -> {target}")
    return errors


def main(argv: list[str]) -> int:
    roots = [Path(a).resolve() for a in argv] or [ROOT]
    errors: list[str] = []
    for root in roots:
        errors.extend(check(root))
    if errors:
        print("Link rotti:")
        print("\n".join(f"  {e}" for e in errors))
        return 1
    print("OK: tutti i link relativi nei file Markdown sono validi.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
