#!/usr/bin/env python3
from __future__ import annotations

import re
import shutil
from pathlib import Path

import markdown
from jinja2 import Environment, FileSystemLoader

BASE_URL = "https://nml-lang.org"
FRONTMATTER = re.compile(r"\A---[ \t]*\r?\n.*?\r?\n---[ \t]*(?:\r?\n|$)", re.S)


def build_site(root: Path) -> Path:
    content = root / "content"
    dist = root / "dist"
    if dist.exists():
        shutil.rmtree(dist)
    dist.mkdir()
    loader = FileSystemLoader([root / "templates", Path(__file__).resolve().parents[1] / "templates"])
    env = Environment(loader=loader, autoescape=False)
    template = env.get_template("base.html")
    sources = {"index.html": content / "index.md", "en/index.html": content / "en" / "index.md"}
    for rel, source in sources.items():
        body = markdown.markdown(
            FRONTMATTER.sub("", source.read_text(encoding="utf-8"), count=1),
            extensions=["fenced_code", "tables"],
        )
        out = dist / rel
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(
            template.render(body=body, base_url=BASE_URL, lang="en" if rel.startswith("en/") else "zh"),
            encoding="utf-8",
        )
    shutil.copy2(content / "CNAME", dist / "CNAME")
    assets = root / "site-kit" / "assets"
    if assets.is_dir():
        shutil.copytree(assets, dist / "assets", dirs_exist_ok=True)
    return dist


if __name__ == "__main__":
    out = build_site(Path.cwd())
    print(f"build: wrote {out}")
