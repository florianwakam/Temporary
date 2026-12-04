import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from debt_score import Judged, fold, score

HEADER = "diff --git a/{0} b/{0}\n--- a/{0}\n+++ b/{0}\n@@ -1,0 +1,3 @@\n"


def diff(path, *lines):
    return HEADER.format(path) + "\n".join(lines) + "\n"


class DebtScoreTest(unittest.TestCase):
    def test_given_no_debt_marker_when_scored_then_it_is_ten(self):
        result = score(diff("src/Quote.cs", "+public int Limit => 5;"))
        self.assertEqual(result.value, 10)
        self.assertEqual(result.findings, [])

    def test_given_a_todo_without_backlog_item_when_scored_then_it_costs_two(self):
        result = score(diff("src/Quote.cs", "+    // TODO: paginate the export"))
        self.assertEqual(result.value, 8)
        self.assertEqual([f.kind for f in result.findings], ["untracked"])

    def test_given_a_todo_naming_its_backlog_item_when_scored_then_it_costs_one(self):
        result = score(diff("src/Quote.cs", "+    // TODO: paginate, docs/backlog/todo/2026-11-03-paginate.md"))
        self.assertEqual(result.value, 9)
        self.assertEqual([f.kind for f in result.findings], ["tracked"])

    def test_given_a_backlog_item_on_the_line_above_when_scored_then_the_debt_is_tracked(self):
        result = score(
            diff("src/Quote.cs", "+    // Until the SFTP opens: docs/backlog/todo/2026-11-03-sftp.md", "+    // HACK: local folder")
        )
        self.assertEqual([f.kind for f in result.findings], ["tracked"])

    def test_given_each_mat_tag_when_scored_then_each_counts(self):
        result = score(diff("run.py", "+# FIXME a", "+# XXX b", "+# hack c"))
        self.assertEqual(len(result.findings), 3)

    def test_given_a_tag_inside_a_string_when_scored_then_it_is_no_debt(self):
        result = score(diff("run.py", '+message = "TODO list"'))
        self.assertEqual(result.findings, [])

    def test_given_an_analyzer_bypass_without_backlog_item_when_scored_then_it_costs_two(self):
        result = score(diff("src/Quote.cs", "+#pragma warning disable S1192"))
        self.assertEqual(result.value, 8)
        self.assertEqual([f.kind for f in result.findings], ["bypass"])

    def test_given_every_bypass_form_when_scored_then_each_is_found(self):
        lines = [
            "+[SuppressMessage(\"Sonar\", \"S107\")]",
            "+var x = 1; // NOSONAR",
            "+    <NoWarn>$(NoWarn);S1192</NoWarn>",
            "+dotnet_diagnostic.S1192.severity = none",
            "+    <TreatWarningsAsErrors>false</TreatWarningsAsErrors>",
            "+// eslint-disable-next-line no-console",
            "+// @ts-ignore",
            "+import os  # noqa: F401",
            "+value = call()  # type: ignore",
            "+#[allow(clippy::unwrap_used)]",
            "+# shellcheck disable=SC2086",
            "+SKIP_COVERAGE_CHECK=1 git commit",
        ]
        result = score(diff("mixed.txt", *lines))
        self.assertEqual(len(result.findings), len(lines))
        self.assertEqual(result.value, 7)

    def test_given_a_skipped_test_when_scored_then_it_costs_two(self):
        result = score(diff("tests/QuoteTests.cs", '+    [Fact(Skip = "flaky")]'))
        self.assertEqual([f.kind for f in result.findings], ["skipped-test"])
        self.assertEqual(result.value, 8)

    def test_given_every_skipped_test_form_when_scored_then_each_is_found(self):
        lines = ["+    [Ignore]", "+@pytest.mark.skip", "+@unittest.skip('x')", "+#[ignore]", "+  it.skip('x', () => {})", "+  xit('x', () => {})"]
        self.assertEqual(len(score(diff("tests/t.txt", *lines)).findings), len(lines))

    def test_given_a_markdown_or_generated_file_when_scored_then_it_is_skipped(self):
        text = diff("Pricing/.agents/skills/x/SKILL.md", "+- a TODO tag costs two points") + diff(
            "Pricing/.agents/harness-budget.baseline", "+# TODO"
        ) + diff("package-lock.json", "+  // TODO")
        self.assertEqual(score(text).findings, [])

    def test_given_a_removed_debt_marker_when_scored_then_it_repays_one(self):
        text = HEADER.format("src/Quote.cs").replace("+1,3", "+1,0") + "-    // TODO: paginate\n"
        result = score(text)
        self.assertEqual(result.value, 10)
        self.assertEqual(result.repaid, 1)

    def test_given_repaid_and_untracked_debt_when_scored_then_repayment_offsets_it(self):
        text = diff("src/Quote.cs", "+    // TODO: a") + "-    // FIXME: b\n"
        self.assertEqual(score(text).value, 9)

    def test_given_an_analyzer_bypass_when_debt_is_repaid_then_the_repayment_offsets_it(self):
        text = diff("src/Quote.cs", "+#pragma warning disable S1192") + "-    // TODO: b\n"
        self.assertEqual(score(text).value, 9)

    def test_given_accidental_debt_when_debt_is_repaid_then_the_repayment_does_not_count(self):
        text = diff("src/Quote.cs", "+public abstract class QuoteRule") + "-    // TODO: b\n"
        self.assertEqual(score(text).value, 7)

    def test_given_findings_when_scored_then_each_names_its_file_and_line(self):
        finding = score(diff("src/Quote.cs", "+int a;", "+    // TODO: b")).findings[0]
        self.assertEqual((finding.path, finding.line), ("src/Quote.cs", 2))

    def test_given_a_jq_alternative_operator_when_scored_then_it_is_no_comment(self):
        result = score(diff("lib/board.jq", "+brief: ($d.brief // null), todo: ($d.todo // null),"))
        self.assertEqual(result.findings, [])

    def test_given_a_hash_in_csharp_code_when_scored_then_only_slashes_open_a_comment(self):
        self.assertEqual(score(diff("src/Quote.cs", '+var tag = $"#{todo}";')).findings, [])

    def test_given_a_bypass_stating_its_reason_when_scored_then_it_costs_one(self):
        result = score(diff("run.sh", "+# shellcheck disable=SC2016  # literal patterns, nothing is expanded"))
        self.assertEqual([f.kind for f in result.findings], ["justified"])
        self.assertEqual(result.value, 9)

    def test_given_a_bypass_naming_its_backlog_item_when_scored_then_it_costs_one(self):
        result = score(diff("src/Quote.cs", "+#pragma warning disable S1192 // docs/backlog/todo/2026-11-03-messages.md"))
        self.assertEqual([f.kind for f in result.findings], ["tracked"])

    def test_given_a_justified_bypass_when_debt_is_repaid_then_the_repayment_counts(self):
        text = diff("run.sh", "+# shellcheck disable=SC2016  # literal patterns, nothing is expanded") + "-# TODO: x\n"
        self.assertEqual(score(text).value, 10)

    def test_given_a_lowercase_tag_inside_a_comment_when_scored_then_it_is_a_word_not_a_tag(self):
        result = score(diff("lib/render.jq", "+# fact, nextStep, brief, todo, decidedAt"))
        self.assertEqual(result.findings, [])

    def test_given_a_tag_inside_backticks_when_scored_then_it_is_quoted_text(self):
        result = score(diff("src/ports.rs", "+    /// the case spec in `todo/`, see `TODO.md`"))
        self.assertEqual(result.findings, [])

    def test_given_a_bypass_quoted_in_backticks_when_scored_then_it_is_no_bypass(self):
        result = score(diff("lefthook.yml", "+        Fix it, or suppress a pattern with `# shellcheck disable=SCxxxx`"))
        self.assertEqual(result.findings, [])

    def test_given_generated_migration_files_when_scored_then_they_are_skipped(self):
        text = diff("Api/Migrations/20261028_CreatePolicy.Designer.cs", "+#pragma warning disable 612, 618") + diff(
            "Api/Migrations/PoliciesDbContextModelSnapshot.cs", "+#pragma warning disable 612, 618"
        ) + diff("Api/Client.g.cs", "+#pragma warning disable CS1591")
        self.assertEqual(score(text).findings, [])

    def test_given_a_bypass_in_a_test_file_when_scored_then_it_costs_one(self):
        for path in ("tools/x/tests/suite.rs", "src/Quote.Tests/QuoteTests.cs", "app/test_run.py", "web/quote.spec.ts"):
            with self.subTest(path=path):
                result = score(diff(path, "+#![allow(clippy::unwrap_used)]", "+#pragma warning disable S1192"))
                self.assertEqual([f.kind for f in result.findings], ["test-scope", "test-scope"])
                self.assertEqual(result.value, 8)

    def test_given_a_skipped_test_in_a_test_file_when_scored_then_it_still_costs_two(self):
        self.assertEqual(score(diff("tests/QuoteTests.cs", "+    [Ignore]")).value, 8)

    def test_given_more_debt_than_points_when_scored_then_it_stops_at_zero(self):
        result = score(diff("src/Quote.cs", *[f"+public abstract class Rule{n}" for n in range(5)]))
        self.assertEqual(result.value, 0)

    def test_given_more_technical_debt_than_three_points_when_scored_then_it_costs_three(self):
        result = score(diff("src/Quote.cs", "+// TODO: a", "+// TODO: b", "+// TODO: c"))
        self.assertEqual(result.value, 7)
        self.assertEqual(result.technical_capped, 3)

    def test_given_a_coverage_exclusion_when_scored_then_it_is_a_bypass(self):
        lines = [
            '+    <AssemblyAttribute Include="System.Diagnostics.CodeAnalysis.ExcludeFromCodeCoverageAttribute" />',
            "+[ExcludeFromCodeCoverage]",
            "+[assembly: ExcludeFromCodeCoverage]",
        ]
        result = score(diff("src/Tool/Tool.csproj", *lines))
        self.assertEqual([f.kind for f in result.findings], ["bypass"] * 3)

    def test_given_a_bypass_whose_reason_is_the_comment_above_when_scored_then_it_is_justified(self):
        result = score(
            diff(
                "src/Tool/Tool.csproj",
                "+  <!--Console entry point, checked by hand-->",
                '+    <AssemblyAttribute Include="System.Diagnostics.CodeAnalysis.ExcludeFromCodeCoverageAttribute" />',
            )
        )
        self.assertEqual([f.kind for f in result.findings], ["justified"])

    def test_given_an_abstract_class_in_production_when_scored_then_it_is_accidental_debt_in_one_module(self):
        result = score(diff("src/Rules/QuoteRule.cs", "+public abstract class QuoteRule"))
        self.assertEqual([(f.kind, f.scope) for f in result.findings], [("inheritance", "module")])
        self.assertEqual(result.value, 7)

    def test_given_an_abstract_class_with_three_subclasses_in_the_diff_when_scored_then_it_is_mitigated(self):
        result = score(
            diff(
                "src/Rules/QuoteRule.cs",
                "+public abstract class QuoteRule",
                "+public sealed class AgeRule : QuoteRule",
                "+public sealed class ZoneRule : QuoteRule",
                "+public sealed class PowerRule : Rules.QuoteRule",
            )
        )
        self.assertEqual([(f.kind, f.scope) for f in result.findings], [("mitigated", None)])
        self.assertEqual(result.value, 9)

    def test_given_an_abstract_class_in_a_test_file_when_scored_then_it_is_no_debt(self):
        self.assertEqual(score(diff("src/Quote.Tests/FixtureBase.cs", "+public abstract class FixtureBase")).findings, [])

    def test_given_a_public_type_in_shared_code_when_scored_then_it_is_accidental_debt_across_projects(self):
        for path in ("src/Common/Clock.cs", "src/Wakam.Pricer.Shared/Clock.cs"):
            with self.subTest(path=path):
                result = score(diff(path, "+public static class Clock"))
                self.assertEqual([(f.kind, f.scope) for f in result.findings], [("shared-code", "projects")])
                self.assertEqual(result.value, 5)

    def test_given_shared_code_with_an_owner_added_in_the_diff_when_scored_then_it_is_mitigated(self):
        text = diff("src/Common/Clock.cs", "+public static class Clock") + diff(".github/CODEOWNERS", "+/src/Common/ @wakam/pricing")
        self.assertEqual([f.kind for f in score(text).findings], ["mitigated"])

    def test_given_a_helper_type_when_scored_then_it_is_accidental_debt_in_one_module(self):
        for path, line in (("src/Quote/QuoteHelper.cs", "+public class QuoteHelper"), ("src/Helpers/Dates.cs", "+internal static class Dates")):
            with self.subTest(path=path):
                result = score(diff(path, line))
                self.assertEqual([(f.kind, f.scope) for f in result.findings], [("helper", "module")])

    def test_given_a_new_production_dependency_when_scored_then_it_is_accidental_debt_in_one_module(self):
        result = score(diff("src/Quote/Quote.csproj", '+    <PackageReference Include="Polly" />'))
        self.assertEqual([(f.kind, f.scope) for f in result.findings], [("dependency", "module")])

    def test_given_a_dependency_upgrade_or_a_test_dependency_when_scored_then_it_is_no_debt(self):
        upgrade = diff("src/Quote/Quote.csproj", '+    <PackageReference Include="Polly" Version="8.1.0" />') + (
            '-    <PackageReference Include="Polly" Version="8.0.0" />\n'
        )
        test = diff("src/Quote.Tests/Quote.Tests.csproj", '+    <PackageReference Include="NUnit" />')
        self.assertEqual(score(upgrade).findings + score(test).findings, [])

    def test_given_a_new_dependency_with_an_adr_in_the_diff_when_scored_then_it_is_mitigated(self):
        text = diff("src/Quote/Quote.csproj", '+    <PackageReference Include="Polly" />') + diff(
            "docs/architecture decision record/0012-retry-with-polly.md", "+# Retry with Polly"
        )
        self.assertEqual([f.kind for f in score(text).findings], ["mitigated"])

    def test_given_judged_accidental_debt_reaching_other_teams_when_scored_then_it_caps_the_score_at_four(self):
        result = score(diff("src/Quote.cs", "+int a;"), [Judged("teams", False, "partner contract without a schema")])
        self.assertEqual(result.value, 4)

    def test_given_irreversible_judged_debt_when_scored_then_it_costs_one_more(self):
        result = score(diff("src/Quote.cs", "+int a;"), [Judged("teams", True, "public endpoint without a contract test")])
        self.assertEqual(result.value, 3)

    def test_given_two_accidental_debts_in_one_module_when_scored_then_the_cost_adds_below_the_cap(self):
        result = score(diff("src/Rules.cs", "+public abstract class A", "+public abstract class B"))
        self.assertEqual(result.value, 4)

    def test_given_capped_accidental_and_judged_debt_when_folded_then_each_line_tells_its_reach(self):
        result = score(diff("src/Rules.cs", "+public abstract class A"), [Judged("teams", True, "partner contract")])
        text = fold(result)
        self.assertIn("🧾 Debt — 🔴 0/10", text)
        self.assertIn("−3: accidental, one module: inheritance: `src/Rules.cs:1`", text)
        self.assertIn("−7: accidental, other teams, irreversible: judged: partner contract", text)
        self.assertIn("capped at 4: accidental debt reaching other teams", text)


if __name__ == "__main__":
    unittest.main()
