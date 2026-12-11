import io
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from export_deck import (  # noqa: E402
    Slide,
    check,
    check_fonts,
    check_layout,
    check_measurement,
    check_presenter,
    check_sources,
    check_timing,
    click_steps,
    contact_groups,
    contrast_ratio,
    chrome,
    find_chrome,
    prune_chrome_cache,
    inside_git_work_tree,
    keep,
    number_slides,
    read_report,
    read_slides,
    smallest,
    split_deck,
    static_page,
)

DECK = """<!doctype html><html><head><title>T</title><script>x()</script></head><body>
<section id="s1" aria-label="Cover &amp; hook"><h1>Hi</h1><aside>(≈ 30 s) <b>Open</b>
 with the story.</aside></section>
<section id="s2"><h1>No label</h1></section>
<style>.player{}</style><script>play()</script></body></html>"""


class SplitDeckTests(unittest.TestCase):
    def test_given_a_deck_when_split_then_every_section_is_kept_in_order(self):
        # When
        _, sections = split_deck(DECK)

        # Then
        self.assertEqual(2, len(sections))
        self.assertIn('id="s2"', sections[1])

    def test_given_a_deck_when_split_then_scripts_are_removed_from_the_head(self):
        # When
        head, _ = split_deck(DECK)

        # Then
        self.assertNotIn("<script", head)


class ReadSlidesTests(unittest.TestCase):
    def test_given_an_aside_when_read_then_notes_are_plain_text_on_one_line(self):
        # Given
        sections = split_deck(DECK)[1]

        # When
        slides = read_slides(sections)

        # Then
        self.assertEqual(Slide("Cover & hook", "(≈ 30 s) Open with the story."), slides[0])

    def test_given_no_label_and_no_aside_when_read_then_title_is_the_heading_and_notes_empty(self):
        # Given
        sections = split_deck(DECK)[1]

        # When
        slides = read_slides(sections)

        # Then
        self.assertEqual(Slide("No label", ""), slides[1])

    def test_given_an_appendix_section_when_read_then_slide_is_marked_appendix(self):
        # Given
        sections = ['<section id="s9" class="paper appendix" aria-label="Sources"><h1>Sources</h1></section>']

        # When
        slides = read_slides(sections)

        # Then
        self.assertEqual(Slide("Sources", "", True), slides[0])

    def test_given_no_label_and_no_heading_when_read_then_title_is_numbered(self):
        # Given
        sections = ['<section id="s1"><p>text</p></section>']

        # When
        slides = read_slides(sections)

        # Then
        self.assertEqual("Slide 1", slides[0].title)


class StaticPageTests(unittest.TestCase):
    def test_given_sections_when_built_then_page_has_print_size_and_no_player(self):
        # Given
        head, sections = split_deck(DECK)

        # When
        page = static_page(head, sections)

        # Then
        self.assertIn("@page{size:1920px 1080px", page)
        self.assertNotIn("play()", page)
        self.assertNotIn(".player", page)


class CheckTests(unittest.TestCase):
    def setUp(self):
        self.dir = Path(tempfile.mkdtemp())

    def _file(self, name, content):
        path = self.dir / name
        path.write_bytes(content)
        return path

    def test_given_matching_pages_and_distinct_renders_when_checked_then_no_problem(self):
        # Given
        pdf = self._file("d.pdf", b"/Type /Page\n/Type /Page\n/Type /Pages")
        images = [[self._file("1.png", b"a")], [self._file("2.png", b"b")]]

        # When
        problems = check([Slide("A", "n"), Slide("B", "n")], ["<section>a</section>", "<section>b</section>"], pdf, images)

        # Then
        self.assertEqual([], problems)

    def test_given_a_blank_extra_page_when_checked_then_page_count_is_reported(self):
        # Given
        pdf = self._file("d.pdf", b"/Type /Page\n/Type /Page\n/Type /Page\n")
        images = [[self._file("1.png", b"a")], [self._file("2.png", b"b")]]

        # When
        problems = check([Slide("A", "n"), Slide("B", "n")], ["<section>a</section>", "<section>b</section>"], pdf, images)

        # Then
        self.assertIn("PDF has 3 pages for 2 slides", problems)

    def test_given_a_slide_pasted_twice_with_another_id_and_missing_notes_when_checked_then_both_are_reported(self):
        # Given
        pdf = self._file("d.pdf", b"/Type /Page\n/Type /Page\n")
        images = [[self._file("1.png", b"a")], [self._file("2.png", b"b")]]
        sections = ['<section id="s1"><h1>Same</h1></section>', '<section id="s2"><h1>Same</h1></section>']

        # When
        problems = check([Slide("A", "n"), Slide("B", "")], sections, pdf, images)

        # Then
        self.assertIn("slide 2 repeats slide 1", problems)
        self.assertIn("slide 2 has no speaker notes", problems)

    def test_given_an_appendix_without_notes_when_checked_then_no_notes_problem(self):
        # Given
        pdf = self._file("d.pdf", b"/Type /Page\n/Type /Page\n")
        images = [[self._file("1.png", b"a")], [self._file("2.png", b"b")]]

        # When
        problems = check([Slide("A", "n"), Slide("Sources", "", True)], ["<section>a</section>", "<section>s</section>"], pdf, images)

        # Then
        self.assertEqual([], problems)

    def test_given_a_click_that_changes_nothing_when_checked_then_it_is_reported(self):
        # Given
        pdf = self._file("d.pdf", b"/Type /Page\n")
        images = [[self._file("1-1.png", b"a"), self._file("1-2.png", b"a")]]

        # When
        problems = check([Slide("A", "n")], ["<section>a</section>"], pdf, images)

        # Then
        self.assertEqual(["slide 1 click 1 reveals nothing"], problems)


class ClickStepsTests(unittest.TestCase):
    def test_given_two_fragments_when_expanded_then_three_steps_reveal_them_in_order(self):
        # Given
        section = '<section><p class="fragment">a</p><p class="big fragment">b</p></section>'

        # When
        steps = click_steps(section)

        # Then
        self.assertEqual(
            [
                '<section><p class="fragment not-yet">a</p><p class="big fragment not-yet">b</p></section>',
                '<section><p class="fragment">a</p><p class="big fragment not-yet">b</p></section>',
                section,
            ],
            steps,
        )

    def test_given_no_fragment_when_expanded_then_one_step(self):
        # Given
        section = '<section><p class="fragmentary">a</p></section>'

        # When
        steps = click_steps(section)

        # Then
        self.assertEqual([section], steps)


class NumberSlidesTests(unittest.TestCase):
    def test_given_a_cover_two_slides_and_an_appendix_when_numbered_then_only_slides_after_the_cover_count(self):
        # Given
        sections = ["<section>c</section>", "<section>a</section>", "<section>b</section>", "<section>s</section>"]
        slides = [Slide("C", "n"), Slide("A", "n"), Slide("B", "n"), Slide("S", "", True)]

        # When
        numbered = number_slides(sections, slides)

        # Then
        self.assertEqual(
            [
                "<section>c</section>",
                '<section>a<div class="export-deck-number">2 / 3</div></section>',
                '<section>b<div class="export-deck-number">3 / 3</div></section>',
                "<section>s</section>",
            ],
            numbered,
        )


class CheckTimingTests(unittest.TestCase):
    def test_given_timings_summing_to_the_duration_when_checked_then_no_problem(self):
        # Given
        slides = [Slide("C", "(≈ 1 min 15) open"), Slide("A", "(≈ 45 s) talk"), Slide("S", "", True)]

        # When
        problems = check_timing(slides, 2)

        # Then
        self.assertEqual([], problems)

    def test_given_timings_far_below_the_duration_when_checked_then_the_gap_is_reported(self):
        # Given
        slides = [Slide("C", "(≈ 60 s) open"), Slide("A", "(≈ 60 s) talk")]

        # When
        problems = check_timing(slides, 5)

        # Then
        self.assertEqual(["speaker notes total 2:00 for a 5 min talk: aim for 3:00 to 5:00"], problems)

    def test_given_timings_over_the_duration_when_checked_then_the_overrun_is_reported(self):
        # Given
        slides = [Slide("C", "(≈ 90 s) open"), Slide("A", "(≈ 60 s) talk")]

        # When
        problems = check_timing(slides, 2)

        # Then
        self.assertEqual(["speaker notes total 2:30 for a 2 min talk: aim for 0:00 to 2:00"], problems)

    def test_given_a_presented_slide_without_timing_when_checked_then_it_is_reported(self):
        # Given
        slides = [Slide("C", "(≈ 60 s) open"), Slide("A", "talk without timing, (≈ 5× faster)")]

        # When
        problems = check_timing(slides, 1)

        # Then
        self.assertEqual(["slide 2 has no (≈ N s) timing in its notes"], problems)


class CheckSourcesTests(unittest.TestCase):
    def test_given_figures_with_and_without_a_source_when_checked_then_only_the_unsourced_slide_is_reported(self):
        # Given
        sections = [
            "<section><h1>42 %</h1></section>",
            "<section><p>70 %</p><footer>Forsgren (2018), Accelerate</footer></section>",
            "<section><p>110 Md $</p><p>Sources : Nvidia, janvier 2026</p></section>",
            "<section><p>18 %</p><aside>Smith (2020)</aside></section>",
            '<section data-no-source><p>coverage 79%</p></section>',
            '<section class="appendix"><p>20 %</p></section>',
        ]
        slides = [Slide("", "")] * 5 + [Slide("", "", True)]

        # When
        problems = check_sources(slides, sections)

        # Then
        self.assertEqual(["slide 4 shows a figure (18 %) with no source on screen"], problems)


class ContrastRatioTests(unittest.TestCase):
    def test_given_white_text_on_black_when_measured_then_ratio_is_21(self):
        # When
        ratio = contrast_ratio([255, 255, 255, 255], 1, [[0, 0, 0, 255]])

        # Then
        self.assertAlmostEqual(21, ratio, places=1)

    def test_given_half_transparent_grey_text_on_a_transparent_layer_over_white_when_measured_then_ratio_is_low(self):
        # When
        ratio = contrast_ratio([0, 0, 0, 255], 0.3, [[0, 0, 0, 0]])

        # Then
        self.assertLess(ratio, 4.5)


class CheckLayoutTests(unittest.TestCase):
    def test_given_small_outside_and_faint_text_when_checked_then_each_kind_is_reported_once_per_slide(self):
        # Given
        ink = {"color": [255, 255, 255, 255], "opacity": 1, "layers": [[0, 0, 0, 255]], "image": False}
        report = [
            {"slide": 2, "text": "tiny", "size": 18, "outside": False, **ink},
            {"slide": 2, "text": "tiny too", "size": 20, "outside": False, **ink},
            {"slide": 3, "text": "cut", "size": 30, "outside": True, **ink},
            {"slide": 4, "text": "faint", "size": 30, "outside": False, **ink, "opacity": 0.2},
            {"slide": 5, "text": "on photo", "size": 30, "outside": False, **ink, "opacity": 0.2, "image": True},
        ]

        # When
        problems = check_layout(report)

        # Then
        self.assertEqual(
            [
                'slide 2: 2 text(s) under 24 px, e.g. "tiny" (18 px)',
                'slide 3: 1 text(s) outside the slide, e.g. "cut"',
                'slide 4: 1 text(s) under 4.5:1 contrast, e.g. "faint" (1.7:1)',
            ],
            problems,
        )


class InsideGitWorkTreeTests(unittest.TestCase):
    def test_given_a_folder_outside_any_repository_when_checked_then_it_is_not_in_a_work_tree(self):
        # Given
        folder = Path(tempfile.mkdtemp()) / "talk" / "out"

        # When
        inside = inside_git_work_tree(folder)

        # Then
        self.assertFalse(inside)

    def test_given_a_folder_of_this_repository_when_checked_then_it_is_in_a_work_tree(self):
        # Given
        folder = Path(__file__).resolve().parent / "not-created-yet"

        # When
        inside = inside_git_work_tree(folder)

        # Then
        self.assertTrue(inside)


class ContactGroupsTests(unittest.TestCase):
    def test_given_five_slides_when_grouped_then_their_final_steps_fill_sheets_of_four(self):
        # Given
        images = [[Path(f"s{n}-1.png"), Path(f"s{n}-2.png")] for n in range(1, 6)]

        # When
        groups = contact_groups(images)

        # Then
        self.assertEqual([[Path(f"s{n}-2.png") for n in range(1, 5)], [Path("s5-2.png")]], groups)


class CheckFontsTests(unittest.TestCase):
    def test_given_a_typeface_that_did_not_load_when_checked_then_it_is_reported(self):
        # When
        problems = check_fonts(["Space Grotesk"])

        # Then
        self.assertEqual(["typeface Space Grotesk did not load: the render fell back to another font"], problems)


class CheckPresenterTests(unittest.TestCase):
    def test_given_a_cover_with_name_and_team_when_checked_then_no_problem(self):
        # Given
        sections = ['<section><h1>Talk</h1><p>Florian Métoz · Équipe Billing</p><aside>Hi</aside></section>']

        # When
        problems = check_presenter(sections, "Florian Métoz", "Billing")

        # Then
        self.assertEqual([], problems)

    def test_given_a_cover_without_team_and_a_name_only_in_notes_when_checked_then_both_are_reported(self):
        # Given
        sections = ["<section><h1>Talk</h1><aside>Florian Métoz</aside></section>", "<section>Billing</section>"]

        # When
        problems = check_presenter(sections, "Florian Métoz", "Billing")

        # Then
        self.assertEqual(
            ["the cover does not show the presenter Florian Métoz", "the cover does not show the team Billing"],
            problems,
        )


    def test_given_a_team_inside_a_longer_word_when_checked_then_it_is_reported(self):
        # Given
        sections = ["<section><h1>Talk</h1><p>Florian Métoz · Équipe Billing</p></section>"]

        # When
        problems = check_presenter(sections, "Florian Métoz", "API")

        # Then
        self.assertEqual(["the cover does not show the team API"], problems)

    def test_given_a_deck_without_sections_when_checked_then_both_are_reported(self):
        # When
        problems = check_presenter([], "Florian Métoz", "Billing")

        # Then
        self.assertEqual(
            ["the cover does not show the presenter Florian Métoz", "the cover does not show the team Billing"],
            problems,
        )


class MeasurementTests(unittest.TestCase):
    def test_given_a_dom_without_report_when_read_then_there_is_no_report(self):
        # When
        report = read_report("<html><body><section></section></body></html>")

        # Then
        self.assertIsNone(report)

    def test_given_no_report_when_checked_then_the_unchecked_measures_are_reported(self):
        # When
        problems = check_measurement(None)

        # Then
        self.assertEqual(["the measure page wrote no report: text size, overflow, contrast and typefaces went unchecked"], problems)

    def test_given_a_report_when_checked_then_its_missing_fonts_are_reported(self):
        # When
        problems = check_measurement({"texts": [], "missingFonts": ["Inter"]})

        # Then
        self.assertEqual(["typeface Inter did not load: the render fell back to another font"], problems)


class FindChromeTests(unittest.TestCase):
    def test_given_chrome_for_testing_cannot_install_when_searched_then_the_local_chrome_is_used(self):
        # Given
        with tempfile.TemporaryDirectory() as folder:
            local = Path(folder) / "google-chrome"
            local.touch()
            located = {"browsers": "/mise/browsers", "google-chrome": str(local)}
            offline = subprocess.CalledProcessError(1, "browsers", stderr=b"getaddrinfo ENOTFOUND")
            with mock.patch.dict("os.environ", {}, clear=True), mock.patch("shutil.which", side_effect=located.get), \
                    mock.patch("subprocess.run", side_effect=offline):
                # When
                found = find_chrome()

        # Then
        self.assertEqual(str(local), found)

    def test_given_chrome_set_to_a_missing_path_when_searched_then_the_export_stops(self):
        # Given
        with mock.patch.dict("os.environ", {"CHROME": "/nowhere/chrome"}, clear=True):
            # When
            with self.assertRaises(SystemExit) as stopped:
                find_chrome()

        # Then
        self.assertIn("/nowhere/chrome", str(stopped.exception))

    def test_given_the_chrome_for_testing_installer_when_searched_then_its_installed_binary_is_used(self):
        # Given
        installed = mock.Mock(stdout=b"chrome@158.0.8127.107 /cache/chrome/Google Chrome for Testing\n")
        located = {"browsers": "/mise/browsers"}
        with mock.patch.dict("os.environ", {}, clear=True), mock.patch("shutil.which", side_effect=located.get), \
                mock.patch("subprocess.run", return_value=installed) as run:
            # When
            found = find_chrome()

        # Then
        self.assertEqual("/cache/chrome/Google Chrome for Testing", found)
        self.assertIn("chrome@stable", run.call_args.args[0])

    def test_given_chrome_installed_per_user_on_windows_when_searched_then_it_is_found(self):
        # Given
        with tempfile.TemporaryDirectory() as local:
            binary = Path(local) / "Google" / "Chrome" / "Application" / "chrome.exe"
            binary.parent.mkdir(parents=True)
            binary.touch()
            with mock.patch.dict("os.environ", {"LOCALAPPDATA": local}, clear=True), mock.patch("shutil.which", return_value=None):
                # When
                found = find_chrome()

        # Then
        self.assertEqual(str(binary), found)

    def test_given_chromium_browser_on_path_when_searched_then_it_is_found(self):
        # Given
        with tempfile.TemporaryDirectory() as folder:
            binary = Path(folder) / "chromium-browser"
            binary.touch()
            located = {"chromium-browser": str(binary)}
            with mock.patch.dict("os.environ", {}, clear=True), mock.patch("shutil.which", side_effect=located.get):
                # When
                found = find_chrome()

        # Then
        self.assertEqual(str(binary), found)


class ChromeTests(unittest.TestCase):
    def test_given_a_render_when_chrome_runs_then_it_never_asks_for_the_os_keychain(self):
        # Given
        with tempfile.TemporaryDirectory() as folder, mock.patch("subprocess.run", return_value=mock.Mock(stdout=b"")) as run:
            # When
            chrome("/bin/chrome", ["--dump-dom", "file:///deck.html"], Path(folder))

        # Then
        self.assertIn("--use-mock-keychain", run.call_args.args[0])
        self.assertIn("--password-store=basic", run.call_args.args[0])


class PruneChromeCacheTests(unittest.TestCase):
    def test_given_an_older_chrome_in_the_cache_when_pruned_then_only_the_installed_one_stays(self):
        # Given
        with tempfile.TemporaryDirectory() as folder:
            cache = Path(folder)
            old, current = cache / "chrome" / "mac_arm-157.0", cache / "chrome" / "mac_arm-158.0"
            binary = current / "app" / "chrome"
            binary.parent.mkdir(parents=True)
            binary.touch()
            old.mkdir()

            # When
            prune_chrome_cache(cache, binary)

            # Then
            remaining = sorted(p.name for p in (cache / "chrome").iterdir())
        self.assertEqual(["mac_arm-158.0"], remaining)


class SmallestTests(unittest.TestCase):
    def test_given_a_lossless_and_a_lossy_encoding_when_compared_then_the_smaller_wins_rewound(self):
        # Given
        lossless, lossy = io.BytesIO(b"png-bytes"), io.BytesIO(b"jpeg-bytes-longer")
        lossless.seek(0, 2)
        lossy.seek(0, 2)

        # When
        chosen = smallest(lossless, lossy)

        # Then
        self.assertIs(lossless, chosen)
        self.assertEqual(0, chosen.tell())


class KeepTests(unittest.TestCase):
    def test_given_stale_renders_when_kept_then_only_the_new_ones_remain(self):
        # Given
        work, renders = Path(tempfile.mkdtemp()), Path(tempfile.mkdtemp()) / "renders"
        renders.mkdir()
        (renders / "s25-1.png").write_bytes(b"old")
        image = work / "s01-1.png"
        image.write_bytes(b"new")

        # When
        keep([[image]], renders)

        # Then
        self.assertEqual(["s01-1.png"], sorted(p.name for p in renders.iterdir()))


if __name__ == "__main__":
    unittest.main()
