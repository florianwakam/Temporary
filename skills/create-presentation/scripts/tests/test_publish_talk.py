import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import publish_talk  # noqa: E402
from publish_talk import file_block, page_id, block_file_name, ressources_anchor, section, summary_blocks, summary_position  # noqa: E402


def heading(block_id, text):
    return {"id": block_id, "type": "heading_2", "heading_2": {"rich_text": [{"plain_text": text}]}}


class RessourcesAnchorTests(unittest.TestCase):
    def test_given_files_under_the_heading_when_searched_then_the_last_file_is_the_anchor(self):
        # Given
        children = [heading("h", "Ressources"), {"id": "pdf", "type": "pdf"}, {"id": "f", "type": "file"}, {"id": "p", "type": "paragraph"}]

        # When
        found = ressources_anchor(children)

        # Then
        self.assertEqual("f", found)

    def test_given_a_ressources_heading_when_searched_then_its_id_is_returned(self):
        # Given
        children = [heading("h1", "Summary"), {"id": "p1", "type": "paragraph"}, heading("h2", "Ressources")]

        # When
        found = ressources_anchor(children)

        # Then
        self.assertEqual("h2", found)

    def test_given_no_ressources_heading_when_searched_then_none(self):
        # Given
        children = [heading("h1", "Summary")]

        # When
        found = ressources_anchor(children)

        # Then
        self.assertIsNone(found)


class PageIdTests(unittest.TestCase):
    def test_given_a_notion_url_when_parsed_then_the_page_id_is_returned(self):
        # When
        found = page_id("https://www.notion.so/acme/Validation-0123456789abcdef0123456789abcdef?pvs=4")

        # Then
        self.assertEqual("0123456789abcdef0123456789abcdef", found)

    def test_given_a_link_to_a_block_when_parsed_then_the_page_id_is_returned(self):
        # When
        found = page_id("https://app.notion.com/p/0123456789abcdef0123456789abcdef#0123456789abcdefaaaaaaaaaaaaaaaa")

        # Then
        self.assertEqual("0123456789abcdef0123456789abcdef", found)


class FileBlockTests(unittest.TestCase):
    def test_given_a_pdf_when_built_then_it_is_a_pdf_block_on_the_upload(self):
        # When
        block = file_block(Path("talk.pdf"), "up-1")

        # Then
        self.assertEqual({"type": "pdf", "pdf": {"type": "file_upload", "file_upload": {"id": "up-1"}}}, block)

    def test_given_a_pptx_when_built_then_it_is_a_file_block_on_the_upload(self):
        # When
        block = file_block(Path("talk-presenter.pptx"), "up-2")

        # Then
        self.assertEqual({"type": "file", "file": {"type": "file_upload", "file_upload": {"id": "up-2"}}}, block)

    def test_given_the_deck_source_when_built_then_it_is_a_file_block_on_the_upload(self):
        # When
        block = file_block(Path("slides.html"), "up-3")

        # Then
        self.assertEqual({"type": "file", "file": {"type": "file_upload", "file_upload": {"id": "up-3"}}}, block)


class MainTests(unittest.TestCase):
    def test_given_an_unreadable_page_when_published_then_nothing_is_uploaded(self):
        # Given
        calls = []

        def refuse(*args, stdin=None):
            calls.append(args[0:2])
            raise SystemExit("ntn api failed: 404")

        with tempfile.TemporaryDirectory() as folder:
            deck = Path(folder) / "talk.pdf"
            deck.write_bytes(b"x")
            with mock.patch.object(publish_talk, "ntn", side_effect=refuse), self.assertRaises(SystemExit):
                # When
                publish_talk.main("0123456789abcdef0123456789abcdef", [deck])

        # Then
        self.assertEqual([("api", "v1/blocks/0123456789abcdef0123456789abcdef/children")], calls)


    def test_given_a_file_over_the_notion_limit_when_published_then_nothing_is_sent(self):
        # Given
        with tempfile.TemporaryDirectory() as folder:
            deck = Path(folder) / "talk.pptx"
            deck.write_bytes(b"x")
            with mock.patch.object(publish_talk, "NOTION_UPLOAD_LIMIT", 0), mock.patch.object(publish_talk, "ntn") as ntn:
                # When
                with self.assertRaises(SystemExit):
                    publish_talk.main("0123456789abcdef0123456789abcdef", [deck])

        # Then
        ntn.assert_not_called()


class SectionTests(unittest.TestCase):
    def test_given_a_summary_with_content_when_searched_then_its_heading_and_body_are_returned(self):
        # Given
        children = [heading("s", "Summary"), {"id": "p", "type": "paragraph"}, heading("r", "Ressources")]

        # When
        found = section(children, {"summary"})

        # Then
        self.assertEqual(("s", [{"id": "p", "type": "paragraph"}]), found)

    def test_given_no_summary_when_searched_then_there_is_no_section(self):
        # When
        found = section([heading("r", "Ressources")], {"summary"})

        # Then
        self.assertIsNone(found)


class SummaryPositionTests(unittest.TestCase):
    def test_given_a_summary_heading_when_placed_then_the_summary_goes_under_it(self):
        # When
        found = summary_position([heading("s", "Summary"), heading("r", "Ressources")])

        # Then
        self.assertEqual(("s", False), found)

    def test_given_no_summary_but_ressources_when_placed_then_a_summary_heading_goes_before_ressources(self):
        # When
        found = summary_position([{"id": "intro", "type": "paragraph"}, heading("r", "Ressources")])

        # Then
        self.assertEqual(("intro", True), found)

    def test_given_ressources_first_and_no_summary_when_placed_then_the_summary_goes_at_the_end(self):
        # When
        found = summary_position([heading("r", "Ressources")])

        # Then
        self.assertEqual((None, True), found)


class FileNameTests(unittest.TestCase):
    def test_given_a_pdf_block_without_name_when_read_then_the_name_comes_from_its_url(self):
        # Given
        block = {"type": "pdf", "pdf": {"type": "file", "file": {"url": "https://s3/abc/2026-12-07-talk.pdf?X-Amz=1"}}}

        # When
        name = block_file_name(block)

        # Then
        self.assertEqual("2026-12-07-talk.pdf", name)

    def test_given_a_file_block_with_a_name_when_read_then_that_name_is_returned(self):
        # Given
        block = {"type": "file", "file": {"type": "file", "name": "talk-presenter.pptx", "file": {"url": "https://s3/abc/x"}}}

        # When
        name = block_file_name(block)

        # Then
        self.assertEqual("talk-presenter.pptx", name)


class RepublishTests(unittest.TestCase):
    def test_given_a_talk_already_published_when_republished_then_the_old_summary_is_deleted_and_same_name_files_are_replaced_in_place(self):
        # Given
        page = "0123456789abcdef0123456789abcdef"
        existing = [
            heading("s", "Summary"),
            {"id": "old-summary", "type": "paragraph"},
            heading("r", "Ressources"),
            {"id": "old-pdf", "type": "pdf", "pdf": {"type": "file", "file": {"url": "https://s3/a/talk.pdf"}}},
            {"id": "other", "type": "file", "file": {"type": "file", "name": "notes.pptx", "file": {"url": "https://s3/b/notes.pptx"}}},
        ]
        calls = []

        def fake(*args, stdin=None):
            calls.append((args, json.loads(stdin) if stdin and args[0] == "api" else None))
            return {"results": existing, "has_more": False} if args[:2] == ("api", f"v1/blocks/{page}/children") and "PATCH" not in args else {"id": "up"}

        with tempfile.TemporaryDirectory() as folder:
            deck = Path(folder) / "talk.pdf"
            deck.write_bytes(b"x")
            with mock.patch.object(publish_talk, "ntn", side_effect=fake):
                # When
                publish_talk.main(page, [deck], "New summary")

        # Then
        deleted = [args[1] for args, _ in calls if "DELETE" in args]
        replaced = [(args[1], body) for args, body in calls if args[1] == "v1/blocks/old-pdf" and "PATCH" in args]
        appended = [body for args, body in calls if args[1].endswith("/children") and "PATCH" in args]
        self.assertEqual(["v1/blocks/old-summary"], deleted)
        self.assertEqual([("v1/blocks/old-pdf", {"pdf": {"file_upload": {"id": "up"}}})], replaced)
        self.assertNotIn("pdf", [block["type"] for body in appended for block in body["children"]])


class SummaryBlocksTests(unittest.TestCase):
    def test_given_a_markdown_table_and_a_line_when_converted_then_a_table_and_a_paragraph_are_built(self):
        # Given
        text = "| Slide | Time |\n|---|---|\n| Cover | 30 s |\n\nQuestions: why now?\n"

        # When
        blocks = summary_blocks(text)

        # Then
        self.assertEqual(["table", "paragraph"], [b["type"] for b in blocks])
        self.assertEqual(2, blocks[0]["table"]["table_width"])
        self.assertEqual(
            [[[{"type": "text", "text": {"content": "Cover"}}], [{"type": "text", "text": {"content": "30 s"}}]]],
            [row["table_row"]["cells"] for row in blocks[0]["table"]["children"][1:]],
        )

    def test_given_a_bullet_when_converted_then_a_bulleted_item_is_built(self):
        # When
        blocks = summary_blocks("- Why now?")

        # Then
        self.assertEqual({"type": "bulleted_list_item", "bulleted_list_item": {"rich_text": [{"type": "text", "text": {"content": "Why now?"}}]}}, blocks[0])


if __name__ == "__main__":
    unittest.main()
