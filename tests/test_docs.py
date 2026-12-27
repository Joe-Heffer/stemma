"""The docs site keeps up with the CLI and its navigation resolves."""

import argparse
import re

import yaml

from stemma.cli import build_parser
from stemma.paths import repo_root

DOCS = repo_root() / "docs"


def test_commands_page_lists_every_command():
    sub = next(a for a in build_parser()._actions if isinstance(a, argparse._SubParsersAction))
    text = (DOCS / "commands.md").read_text()
    # analyze is an alias of analyse, so only the British spelling needs listing.
    missing = [c for c in sub.choices if c != "analyze" and not re.search(rf"`stemma {c}\b", text)]
    assert not missing


def test_nav_entries_have_pages():
    nav = yaml.safe_load((DOCS / "_config.yml").read_text())["nav"]
    for item in nav:
        name = item["url"].strip("/").removesuffix(".html") or "index"
        assert (DOCS / f"{name}.md").is_file(), item["url"]
