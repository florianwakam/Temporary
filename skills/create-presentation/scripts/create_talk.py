"""Create a TechTalk Talk in the Notion Talks data source, owned by the account `ntn` is logged in as,
with empty Summary and Ressources sections, and print its URL.

Run: python3 create_talk.py "<[Category] cover h1>" "<pitch>" <minutes>
Needs `ntn` (pinned in the skill's .mise.toml) authenticated by `ntn login` as the presenter.
"""

from __future__ import annotations

import argparse
import json
import sys

from publish_talk import heading_block, ntn, text

TALKS = "00000000-0000-0000-0000-000000000000"
FORMATS = ((15, "Lightning (~10min)"), (38, "Medium (~30min)"), (68, "Regular (~45min)"))
LONGEST = "Long (~1H30)"


def talk_format(minutes: int) -> str:
    return next((name for limit, name in FORMATS if minutes < limit), LONGEST)


def talk_page(title: str, description: str, talk_format_name: str, owner: str) -> dict:
    return {
        "parent": {"type": "data_source_id", "data_source_id": TALKS},
        "properties": {
            "Title": {"title": text(title)},
            "Description": {"rich_text": text(description)},
            "Format": {"select": {"name": talk_format_name}},
            "Owned By": {"people": [{"id": owner}]},
        },
        "children": [heading_block("Summary"), heading_block("Ressources")],
    }


def logged_in_user() -> str:
    me = ntn("api", "v1/users/me")
    owner = me.get("bot", {}).get("owner", {}).get("user", {}).get("id") if me.get("type") == "bot" else me.get("id")
    if not owner:
        sys.exit("ntn is not logged in as a person: run `ntn login` as the presenter.")
    return owner


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("title")
    parser.add_argument("description")
    parser.add_argument("minutes", type=int)
    options = parser.parse_args()
    page = talk_page(options.title, options.description, talk_format(options.minutes), logged_in_user())
    print(ntn("api", "v1/pages", "-X", "POST", "-d", "@-", stdin=json.dumps(page).encode())["url"])
