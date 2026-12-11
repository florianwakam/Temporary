"""Attach a talk's PDF, presenter PPTX and slides.html source under the Ressources heading of its Notion Talk page, and write a
Markdown summary (tables, bullets, lines) under its Summary heading. A republish replaces: a file of the same name
is swapped inside its block, which keeps the size set in Notion; the previous summary goes to the Notion trash.

Run: python3 publish_talk.py <talk-page-id-or-url> <name>.pdf <name>-presenter.pptx slides.html [--summary summary.md]
Needs `ntn` (pinned in the skill's .mise.toml) authenticated by NOTION_API_TOKEN or `ntn login`.
"""

from __future__ import annotations

import argparse
import itertools
import json
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote, urlparse

RESSOURCES = {"ressources", "resources"}
SUMMARY = {"summary", "résumé"}
NOTION_UPLOAD_LIMIT = 20 * 1024 * 1024
TABLE_RULE = re.compile(r"^\|[\s:|-]+\|$")
BULLET = "- "
HEADINGS = ("heading_1", "heading_2", "heading_3")
PAGE_ID = re.compile(r"([0-9a-f]{32}|[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})", re.I)
MIME = {
    ".pdf": "application/pdf",
    ".pptx": "application/vnd.openxmlformats-officedocument.presentationml.presentation",
    ".html": "text/html",
}
BLOCK_TYPE = {".pdf": "pdf", ".pptx": "file", ".html": "file"}
PAGE_SIZE = 100


def page_id(page: str) -> str:
    found = PAGE_ID.findall(re.split(r"[#?]", page)[0])
    if not found:
        sys.exit(f"No Notion page id in {page}")
    return found[-1]


def ressources_anchor(children: list[dict]) -> str | None:
    for index, block in enumerate(children):
        if block.get("type") in HEADINGS and heading_text(block).strip().lower() in RESSOURCES:
            anchor = block["id"]
            for following in children[index + 1 :]:
                if following.get("type") not in BLOCK_TYPE.values():
                    break
                anchor = following["id"]
            return anchor
    return None


def section(children: list[dict], names: set[str]) -> tuple[str, list[dict]] | None:
    for index, block in enumerate(children):
        if block.get("type") in HEADINGS and heading_text(block).strip().lower() in names:
            return block["id"], list(itertools.takewhile(lambda b: b.get("type") not in HEADINGS, children[index + 1 :]))
    return None


def block_file_name(block: dict) -> str:
    content = block.get(block.get("type"), {})
    return content.get("name") or unquote(urlparse(content.get("file", {}).get("url", "")).path).rsplit("/", 1)[-1]


def replaced_files(children: list[dict], files: list[Path]) -> dict[str, str]:
    found = section(children, RESSOURCES)
    blocks = itertools.takewhile(lambda b: b.get("type") in BLOCK_TYPE.values(), found[1] if found else [])
    kinds = {file.name: BLOCK_TYPE[file.suffix] for file in files}
    return {block_file_name(block): block["id"] for block in blocks if kinds.get(block_file_name(block)) == block["type"]}


def text(content: str) -> list[dict]:
    return [{"type": "text", "text": {"content": content}}]


def summary_blocks(markdown: str) -> list[dict]:
    blocks: list[dict] = []
    rows: list[list[str]] = []
    for line in [*markdown.splitlines(), ""]:
        line = line.strip()
        if line.startswith("|"):
            if not TABLE_RULE.match(line):
                rows.append([cell.strip() for cell in line.strip("|").split("|")])
            continue
        if rows:
            blocks.append(table_block(rows))
            rows = []
        if line.startswith(BULLET):
            blocks.append({"type": "bulleted_list_item", "bulleted_list_item": {"rich_text": text(line[len(BULLET) :])}})
        elif line:
            blocks.append({"type": "paragraph", "paragraph": {"rich_text": text(line)}})
    return blocks


def table_block(rows: list[list[str]]) -> dict:
    width = max(len(row) for row in rows)
    cells = [[text(cell) for cell in row + [""] * (width - len(row))] for row in rows]
    children = [{"type": "table_row", "table_row": {"cells": row}} for row in cells]
    return {"type": "table", "table": {"table_width": width, "has_column_header": True, "has_row_header": False, "children": children}}


def heading_text(block: dict) -> str:
    return "".join(part.get("plain_text", "") for part in block[block["type"]].get("rich_text", []))


def file_block(file: Path, upload_id: str) -> dict:
    kind = BLOCK_TYPE[file.suffix]
    return {"type": kind, kind: {"type": "file_upload", "file_upload": {"id": upload_id}}}


def replace_file(block_id: str, file: Path) -> None:
    kind = BLOCK_TYPE[file.suffix]
    body = {kind: {"file_upload": {"id": upload(file)}}}
    ntn("api", f"v1/blocks/{block_id}", "-X", "PATCH", "-d", "@-", stdin=json.dumps(body).encode())


def heading_block(title: str) -> dict:
    return {"type": "heading_2", "heading_2": {"rich_text": text(title)}}


def ntn(*args: str, stdin: bytes | None = None) -> dict:
    try:
        feed = {"input": stdin} if stdin is not None else {"stdin": subprocess.DEVNULL}
        done = subprocess.run(["ntn", *args], capture_output=True, check=True, **feed)
    except FileNotFoundError:
        sys.exit("ntn not found: run `mise install` in the skill folder, or hand the files over to the user.")
    except subprocess.CalledProcessError as failure:
        sys.exit(f"ntn {args[0]} failed: {failure.stderr.decode(errors='replace')[-2000:]}")
    return json.loads(done.stdout)


def upload(file: Path) -> str:
    return ntn("files", "create", "--json", "--filename", file.name, "--content-type", MIME[file.suffix], stdin=file.read_bytes())["id"]


def children(page: str) -> list[dict]:
    blocks, cursor = [], None
    while True:
        query = [f"page_size=={PAGE_SIZE}"] + ([f"start_cursor=={cursor}"] if cursor else [])
        listed = ntn("api", f"v1/blocks/{page}/children", *query)
        blocks += listed["results"]
        if not listed.get("has_more"):
            return blocks
        cursor = listed["next_cursor"]


def summary_position(children: list[dict]) -> tuple[str | None, bool]:
    found = section(children, SUMMARY)
    if found:
        return found[0], False
    ressources = next((i for i, b in enumerate(children) if b.get("type") in HEADINGS and heading_text(b).strip().lower() in RESSOURCES), 0)
    return (children[ressources - 1]["id"], True) if ressources else (None, True)


def append(page: str, anchor: str | None, title: str, blocks: list[dict], with_heading: bool | None = None) -> None:
    with_heading = not anchor if with_heading is None else with_heading
    body: dict = {"children": [heading_block(title), *blocks] if with_heading else blocks}
    if anchor:
        body["position"] = {"type": "after_block", "after_block": {"id": anchor}}
    ntn("api", f"v1/blocks/{page}/children", "-X", "PATCH", "-d", "@-", stdin=json.dumps(body).encode())


def main(page: str, files: list[Path], summary: str | None = None) -> None:
    too_big = [file.name for file in files if file.stat().st_size > NOTION_UPLOAD_LIMIT]
    if too_big:
        sys.exit(f"Over the {NOTION_UPLOAD_LIMIT // 2**20} MiB Notion upload limit: {', '.join(too_big)}. Lighten the images or split the deck.")
    page = page_id(page)
    blocks = children(page)
    old_summary, files_anchor = section(blocks, SUMMARY), ressources_anchor(blocks)
    in_place = replaced_files(blocks, files)
    stale: list[str] = []
    if summary:
        anchor, with_heading = summary_position(blocks)
        append(page, anchor, "Summary", summary_blocks(summary), with_heading)
        stale = [block["id"] for block in old_summary[1]] + stale if old_summary else stale
    for file in files:
        if file.name in in_place:
            replace_file(in_place[file.name], file)
    added = [file for file in files if file.name not in in_place]
    if added:
        append(page, files_anchor, "Ressources", [file_block(file, upload(file)) for file in added])
    for block in stale:
        ntn("api", f"v1/blocks/{block}", "-X", "DELETE")
    print(f"Updated {page}: {len(in_place)} file(s) replaced in place, {len(added)} added under Ressources{', summary under Summary' if summary else ''}, {len(stale)} old block(s) trashed")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("page")
    parser.add_argument("files", nargs="*", type=Path)
    parser.add_argument("--summary", type=Path, help="Markdown file appended under the Summary heading")
    options = parser.parse_args()
    if any(file.suffix not in MIME for file in options.files) or not (options.files or options.summary):
        parser.error("give the .pdf / .pptx / .html files, a --summary file, or both")
    main(options.page, options.files, options.summary.read_text() if options.summary else None)
