import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from create_talk import TALKS, talk_format, talk_page  # noqa: E402


class TalkFormatTests(unittest.TestCase):
    def test_given_each_offered_duration_when_mapped_then_the_nearest_format_is_picked(self):
        # When
        formats = [talk_format(minutes) for minutes in (10, 20, 30, 45, 90)]

        # Then
        self.assertEqual(
            ["Lightning (~10min)", "Medium (~30min)", "Medium (~30min)", "Regular (~45min)", "Long (~1H30)"],
            formats,
        )


class TalkPageTests(unittest.TestCase):
    def test_given_a_pitch_when_built_then_the_talk_has_its_properties_and_sections(self):
        # When
        page = talk_page("[Tech] P = BQP", "Why it matters", "Medium (~30min)", "user-1")

        # Then
        self.assertEqual({"type": "data_source_id", "data_source_id": TALKS}, page["parent"])
        self.assertEqual("[Tech] P = BQP", page["properties"]["Title"]["title"][0]["text"]["content"])
        self.assertEqual("Why it matters", page["properties"]["Description"]["rich_text"][0]["text"]["content"])
        self.assertEqual({"select": {"name": "Medium (~30min)"}}, page["properties"]["Format"])
        self.assertEqual({"people": [{"id": "user-1"}]}, page["properties"]["Owned By"])
        self.assertEqual(["Summary", "Ressources"], [b["heading_2"]["rich_text"][0]["text"]["content"] for b in page["children"]])


if __name__ == "__main__":
    unittest.main()
