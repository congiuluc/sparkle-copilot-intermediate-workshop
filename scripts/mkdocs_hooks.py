"""MkDocs hooks for the workshop site.

Relative links that point outside ``docs/`` (e.g. ``../../.vscode/settings.json``
or ``../README.md``) cannot be served by GitHub Pages. They are rewritten to
absolute URLs in the source repository (``repo_url``), so the same Markdown
works both on GitHub and on the published site.
"""

from __future__ import annotations

import posixpath
import re

FENCE_RE = re.compile(r"^(\s*)(```|~~~)")
LINK_RE = re.compile(r"(\]\()(\s*<?)([^)\s>]+)")


def _rewrite_target(target: str, page_src: str, repo_url: str, branch: str) -> str:
    if re.match(r"^[a-z][a-z0-9+.-]*:", target, re.I) or target.startswith(("#", "/")):
        return target
    path, sep, anchor = target.partition("#")
    if not path:
        return target
    resolved = posixpath.normpath(posixpath.join("docs", posixpath.dirname(page_src), path))
    if resolved == "docs" or resolved.startswith("docs/"):
        return target
    kind = "blob" if posixpath.splitext(resolved)[1] else "tree"
    resolved = "" if resolved == "." else resolved
    url = f"{repo_url.rstrip('/')}/{kind}/{branch}/{resolved}".rstrip("/")
    return f"{url}{sep}{anchor}"


def on_page_markdown(markdown, page, config, files):
    repo_url = config.get("repo_url")
    if not repo_url:
        return markdown
    branch = config.get("extra", {}).get("repo_branch", "main")
    src = page.file.src_uri

    out, in_fence = [], False
    for line in markdown.split("\n"):
        if FENCE_RE.match(line):
            in_fence = not in_fence
        if not in_fence:
            line = LINK_RE.sub(
                lambda m: m.group(1) + m.group(2) + _rewrite_target(m.group(3), src, repo_url, branch),
                line,
            )
        out.append(line)
    return "\n".join(out)
