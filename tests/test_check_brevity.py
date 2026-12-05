import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "get-to-the-point" / "scripts" / "check_brevity.py"
RULES = ROOT / "get-to-the-point" / "references" / "rules.md"
sys.path.insert(0, str(SCRIPT.parent))

from check_brevity import check, load_thresholds  # noqa: E402

T = load_thresholds(RULES)


def ids(findings):
    return {f.rule_id for f in findings}


def of(findings, rule_id):
    return [f for f in findings if f.rule_id == rule_id]


def W(n, word="pump"):
    return " ".join([word] * n)


def sentences(n):
    return " ".join(["The crew arrives."] * n)


class Thresholds(unittest.TestCase):
    def test_nine_keys(self):
        self.assertEqual(len(T), 9)
        self.assertIn("short_note_max_words", T)
        self.assertEqual(len(T["v1_formats"]), 7)


class Headline(unittest.TestCase):
    def test_headline_at_limit_passes(self):
        d = W(T["headline_max_words"]) + "\n\nA lede here."
        self.assertNotIn("GTP-STRUCT-HEADLINE", ids(check(d, T)))

    def test_headline_over_limit_errors(self):
        d = W(T["headline_max_words"] + 1) + "\n\nA lede here."
        f = of(check(d, T), "GTP-STRUCT-HEADLINE")
        self.assertEqual(f[0].severity, "error")

    def test_subject_prefix_not_counted(self):
        d = "Subject: " + W(T["headline_max_words"]) + "\n\nTeam,\n\nA lede here."
        self.assertNotIn("GTP-STRUCT-HEADLINE", ids(check(d, T, fmt="email")))

    def test_item_label_not_counted(self):
        d = ("Brief Weekly\n10 words, 1 min, 1 item\n\n## 1 big thing: "
             + W(T["headline_max_words"]) + "\n\nA lede here.")
        self.assertNotIn("GTP-STRUCT-HEADLINE", ids(check(d, T, fmt="newsletter")))

    def test_label_not_counted_in_headline(self):
        d = "**Why it matters:** " + W(T["headline_max_words"]) + "\n\nA lede here."
        self.assertNotIn("GTP-STRUCT-HEADLINE", ids(check(d, T)))


class LedeAndLabels(unittest.TestCase):
    def test_lede_over_sentence_limit_errors(self):
        d = "Pump late\n\n" + sentences(T["lede_max_sentences"] + 1)
        self.assertEqual(of(check(d, T), "GTP-STRUCT-LEDE")[0].severity, "error")

    def test_lede_at_limit_passes(self):
        d = "Pump late\n\n" + sentences(T["lede_max_sentences"])
        self.assertNotIn("GTP-STRUCT-LEDE", ids(check(d, T)))

    def test_email_salutation_and_signoff_skipped(self):
        d = ("Pump arrives late\n\nTeam,\n\nThe install moves to Saturday.\n\n"
             "**Why it matters:** Two beds stay dry.\n\nThanks,\n-Sam")
        self.assertFalse({"GTP-STRUCT-LEDE", "GTP-STRUCT-WHY"} & ids(check(d, T, fmt="email")))

    def test_missing_why_it_matters_warns(self):
        d = "Pump late\n\nThe crew arrives soon.\n\n" + W(T["short_note_max_words"])
        f = of(check(d, T), "GTP-STRUCT-WHY")
        self.assertEqual(f[0].severity, "warn")

    def test_why_three_sentences_warns(self):
        base = "Pump late\n\nThe crew arrives soon.\n\n**Why it matters:** "
        pad = "\n\n" + W(T["short_note_max_words"])
        self.assertEqual(of(check(base + sentences(3) + pad, T), "GTP-STRUCT-WHY")[0].severity, "warn")
        self.assertNotIn("GTP-STRUCT-WHY", ids(check(base + sentences(2) + pad, T)))

    def test_short_note_skips_why_and_label(self):
        n = T["short_note_max_words"]
        d = "Pump late\n\n" + W(n - 2) + "."
        self.assertEqual(len(d.split()), n)
        self.assertFalse({"GTP-STRUCT-WHY", "GTP-STYLE-LABEL-BOLD"} & ids(check(d, T)))

    def test_just_over_short_note_requires_label(self):
        d = "Pump late\n\n" + W(T["short_note_max_words"] - 1) + "."
        self.assertIn("GTP-STRUCT-WHY", ids(check(d, T)))

    def test_label_not_bold_warns(self):
        d = "Pump late\n\nThe crew comes.\n\nWhy it matters: x\n\n" + W(T["short_note_max_words"])
        f = of(check(d, T), "GTP-STYLE-LABEL-BOLD")
        self.assertEqual(f[0].severity, "warn")

    def test_bold_colon_outside_passes(self):
        d = "Pump late\n\nThe crew comes.\n\n**Why it matters**: x\n\n" + W(T["short_note_max_words"])
        self.assertNotIn("GTP-STYLE-LABEL-BOLD", ids(check(d, T)))
        self.assertNotIn("GTP-STRUCT-WHY", ids(check(d, T)))

    def test_curly_apostrophe_label(self):
        d = "Pump late\n\nThe crew comes.\n\nWhat\u2019s next: x\n\n" + W(T["short_note_max_words"])
        self.assertIn("GTP-STYLE-LABEL-BOLD", ids(check(d, T)))

    def test_custom_bold_label_counts_as_label(self):
        d = "Pump late\n\nThe crew comes.\n\n**What I need:** x\n\n" + W(T["short_note_max_words"])
        self.assertNotIn("GTP-STRUCT-WHY", ids(check(d, T)))

    def test_plain_mode_accepts_caps_labels(self):
        d = "Short headline\n\nOne sentence lede.\n\nWHY IT MATTERS: Because." + " More words here." * 10
        self.assertFalse({"GTP-STYLE-LABEL-BOLD", "GTP-STRUCT-WHY"} & ids(check(d, T, plain=True)))

    def test_caps_label_not_accepted_without_plain(self):
        d = "Short headline\n\nOne sentence lede.\n\nWHY IT MATTERS: Because.\n\n" + "More words here. " * 20
        self.assertIn("GTP-STYLE-LABEL-BOLD", ids(check(d, T)))

    def test_plain_mode_caps_labels_on_long_draft(self):
        d = "Short headline\n\nOne sentence lede.\n\nWHY IT MATTERS: Because.\n\n" + "More words here. " * 20
        self.assertGreater(len(d.split()), T["short_note_max_words"])
        self.assertFalse({"GTP-STYLE-LABEL-BOLD", "GTP-STRUCT-WHY"} & ids(check(d, T, plain=True)))


class Dashes(unittest.TestCase):
    def test_em_and_en_dash_error(self):
        for ch in ("\u2014", "\u2013"):
            f = of(check("Head\n\nA lede " + ch + " here.", T), "GTP-HOUSE-NO-DASH")
            self.assertEqual(f[0].severity, "error")
            self.assertEqual(f[0].line, 3)

    def test_markdown_bullets_not_dashes(self):
        d = "Head\n\nA lede here.\n\n- one\n- two\n- three"
        self.assertNotIn("GTP-HOUSE-NO-DASH", ids(check(d, T)))


class SentencesAndParagraphs(unittest.TestCase):
    def test_long_sentence_warns(self):
        d = "Head\n\nThe " + W(T["sentence_max_words"]) + " now."
        f = of(check(d, T), "GTP-WORDS-SENTENCE-LEN")
        self.assertEqual(f[0].severity, "warn")

    def test_sentence_at_limit_passes(self):
        d = "Head\n\n" + W(T["sentence_max_words"]) + "."
        self.assertNotIn("GTP-WORDS-SENTENCE-LEN", ids(check(d, T)))

    def test_list_items_checked_separately(self):
        d = "Head\n\nA lede here.\n\n- one short\n- two short\n- three short"
        self.assertNotIn("GTP-WORDS-SENTENCE-LEN", ids(check(d, T)))

    def test_long_list_item_warns(self):
        d = "Head\n\nA lede here.\n\n- ok\n- " + W(T["sentence_max_words"] + 1)
        self.assertIn("GTP-WORDS-SENTENCE-LEN", ids(check(d, T)))

    def test_abbreviation_and_decimal_do_not_split(self):
        d = "Head\n\nThe crew, e.g. Mr. Lee, costs 4.5 less. Done."
        self.assertEqual(of(check(d, T), "GTP-STYLE-PARAGRAPH-LEN"), [])
        d2 = "Head\n\n" + "Dr. Lee met Mr. Wu. " * 1 + "It cost 4.5 dollars."
        self.assertNotIn("GTP-STYLE-PARAGRAPH-LEN", ids(check(d2, T)))

    def test_dotted_abbreviations_do_not_split(self):
        for lede in ("The U.S. economy grew.", "The call is at 3 p.m. on Friday."):
            self.assertNotIn("GTP-STRUCT-LEDE", ids(check("Head\n\n" + lede, T)), lede)

    def test_long_paragraph_warns(self):
        d = "Head\n\nA lede.\n\n" + sentences(T["paragraph_max_sentences"] + 1)
        self.assertEqual(of(check(d, T), "GTP-STYLE-PARAGRAPH-LEN")[0].severity, "warn")

    def test_paragraph_at_limit_passes(self):
        d = "Head\n\nA lede.\n\n" + sentences(T["paragraph_max_sentences"])
        self.assertNotIn("GTP-STYLE-PARAGRAPH-LEN", ids(check(d, T)))

    def test_list_exempt_from_paragraph_len(self):
        d = "Head\n\nA lede.\n\n" + "\n".join("- item %s." % w for w in "abcdef")
        self.assertNotIn("GTP-STYLE-PARAGRAPH-LEN", ids(check(d, T)))


class WeakWords(unittest.TestCase):
    def test_weak_word_warns(self):
        w = T["weak_words"][0]
        f = of(check("Head\n\nWe " + w + " it.", T), "GTP-WORDS-WEAK")
        self.assertEqual(f[0].severity, "warn")
        self.assertIn(w, f[0].message)

    def test_weak_word_inflection_and_phrase(self):
        d = "Head\n\nHe leverages it. In order to win, go."
        self.assertEqual(len(of(check(d, T), "GTP-WORDS-WEAK")), 2)

    def test_weak_word_whole_word_only(self):
        d = "Head\n\nThe imposition and the positive result stand."
        self.assertNotIn("GTP-WORDS-WEAK", ids(check(d, T)))

    def test_weak_word_case_and_accent_insensitive(self):
        d = "Head\n\nUTILIZE it. Raison d\u2019\u00eatre matters."
        self.assertEqual(len(of(check(d, T), "GTP-WORDS-WEAK")), 2)


class ReadingTime(unittest.TestCase):
    def test_reading_time_whole_minute(self):
        d = "Head\n\n" + W(T["reading_wpm"] - 1) + "."
        f = of(check(d, T), "GTP-INFO-COUNT")
        self.assertEqual(f[0].severity, "info")
        self.assertIn("1 min", f[0].message)

    def test_reading_time_half_minute(self):
        d = "Head\n\n" + W(399) + "."
        self.assertIn("1\u00bd min", of(check(d, T), "GTP-INFO-COUNT")[0].message)

    def test_reading_time_minimum_half_minute(self):
        self.assertIn("\u00bd min", of(check("Head\n\nTiny.", T), "GTP-INFO-COUNT")[0].message)


class Fidelity(unittest.TestCase):
    def fid(self, draft, source, **kw):
        return of(check(draft, T, source=source, **kw), "GTP-HOUSE-FIDELITY-NUMBERS")

    def test_fidelity_flags_new_number(self):
        src = "Budget is $4.2M, up 12% since March 3."
        d = "Budget up\n\nThe budget is $4.5M, up 12%."
        f = self.fid(d, src)
        self.assertEqual(f[0].severity, "error")
        self.assertIn("4.5", f[0].message)
        self.assertEqual(len(f), 1)

    def test_no_source_no_fidelity_check(self):
        self.assertNotIn("GTP-HOUSE-FIDELITY-NUMBERS", ids(check("Head\n\nCost 99.", T)))

    def test_fidelity_accepts_reformatted_number(self):
        self.assertEqual(self.fid("Budget\n\nIt is 4.2 million dollars.", "It is $4.2M."), [])
        self.assertEqual(self.fid("Budget\n\nIt is 1,500 dollars.", "It is 1.5 thousand dollars."), [])
        self.assertEqual(self.fid("Budget\n\nUp 12%.", "Up 12 percent."), [])

    def test_fidelity_accepts_number_word(self):
        self.assertEqual(self.fid("Vendors\n\nWe have 3 vendors.", "We have three vendors."), [])
        self.assertEqual(self.fid("Vendors\n\nWe have three vendors.", "We have 3 vendors."), [])

    def test_fidelity_exempts_format_numbers(self):
        d = ("Brief Weekly\n650 words, 2\u00bd min, 2 items\n\n## 1 big thing: Pump late\n\n"
             "Crew comes.\n\n1. Rain\n2) Parts")
        self.assertEqual(self.fid(d, "Crew comes.", fmt="newsletter"), [])

    def test_fidelity_exempts_own_counts(self):
        src = "Rain, parts and crew delayed the pump."
        ok = "Pump late\n\nThree reasons explain it.\n\n- Rain\n- Parts\n- Crew"
        bad = "Pump late\n\nFive reasons explain it.\n\n- Rain\n- Parts\n- Crew"
        self.assertEqual(self.fid(ok, src), [])
        self.assertEqual(self.fid(ok.replace("Three", "3"), src), [])
        self.assertEqual(self.fid(bad, src)[0].severity, "error")

    def test_own_count_matches_any_single_list_not_total(self):
        src = "Rain delayed the pump."
        d = "Pump late\n\nSix reasons explain it.\n\n- a\n- b\n- c\n\nMore:\n\n- d\n- e\n- f"
        self.assertEqual(len(self.fid(d, src)), 1)

    def test_own_count_matches_heading_count(self):
        d = "Deck\n\nTwo ideas follow.\n\n## First\n\nText.\n\n## Second\n\nText."
        self.assertEqual(self.fid(d, "Text.", fmt="presentation"), [])

    def test_own_count_needs_counted_noun(self):
        d = "Pump late\n\nThree vendors replied.\n\n- a\n- b\n- c"
        self.assertEqual(len(self.fid(d, "Vendors replied.")), 1)

    def test_fidelity_allow_numbers(self):
        d = "Meeting\n\nPlan for 25 minutes."
        self.assertEqual(len(self.fid(d, "Plan a meeting.")), 1)
        self.assertEqual(self.fid(d, "Plan a meeting.", allow_numbers=("25",)) , [])

    def test_fidelity_flags_changed_quarter(self):
        f = self.fid("Goals\n\nRevenue hit Q4 goals.", "Revenue hit Q3 goals.")
        self.assertEqual(len(f), 1)
        self.assertIn("Q4", f[0].message)

    def test_fidelity_accepts_same_quarter(self):
        self.assertEqual(self.fid("Goals\n\nRevenue hit Q3 goals.", "Revenue hit Q3 goals."), [])
        self.assertEqual(self.fid("Goals\n\nFY26 and H2 plans.", "Plans for fy26 and h2."), [])

    def test_pronoun_one_not_a_number(self):
        self.assertEqual(self.fid("Head\n\nNo one knows which one of them.", "Nothing."), [])


class Formats(unittest.TestCase):
    def test_social_skips_headline_and_lede(self):
        d = W(15) + ". Another sentence. And another one."
        self.assertFalse({"GTP-STRUCT-HEADLINE", "GTP-STRUCT-LEDE", "GTP-STRUCT-WHY"} & ids(check(d, T, fmt="social")))

    def test_newsletter_items_checked_individually(self):
        m = T["headline_max_words"]
        d = ("Brief Weekly\n650 words, 2\u00bd min, 2 items\n\n"
             "## 1 big thing: " + W(m) + "\n\nFirst lede.\n\n**Why it matters:** Because.\n\n"
             "## " + W(m + 1) + "\n\nSecond lede.\n\n**Why it matters:** Because.")
        f = of(check(d, T, fmt="newsletter"), "GTP-STRUCT-HEADLINE")
        self.assertEqual(len(f), 1)
        self.assertEqual(f[0].line, 10)

    def test_newsletter_item_lede_and_why_checked(self):
        d = ("Brief Weekly\n650 words, 2\u00bd min, 1 item\n\n## " + W(3) + "\n\n" + sentences(2)
             + "\n\n" + W(T["short_note_max_words"]))
        r = ids(check(d, T, fmt="newsletter"))
        self.assertIn("GTP-STRUCT-LEDE", r)
        self.assertIn("GTP-STRUCT-WHY", r)

    def test_presentation_checks_slide_titles_only(self):
        d = "# Deck\n\n## " + W(T["headline_max_words"] + 1) + "\n\nOne point. Two point. Three point. Four point."
        r = ids(check(d, T, fmt="presentation"))
        self.assertIn("GTP-STRUCT-HEADLINE", r)
        self.assertFalse({"GTP-STRUCT-LEDE", "GTP-STRUCT-WHY"} & r)

    def test_meeting_applies_all_three(self):
        d = "Sync agenda\n\n" + sentences(2) + "\n\n" + W(T["short_note_max_words"])
        r = ids(check(d, T, fmt="meeting"))
        self.assertIn("GTP-STRUCT-LEDE", r)
        self.assertIn("GTP-STRUCT-WHY", r)

    def test_unknown_format_raises(self):
        with self.assertRaises(ValueError):
            check("Head", T, fmt="poem")


class Cli(unittest.TestCase):
    def run_cli(self, text, *args):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "draft.md"
            p.write_text(text, encoding="utf-8")
            return subprocess.run([sys.executable, str(SCRIPT), str(p), *args],
                                  capture_output=True, text=True)

    def test_cli_exit_codes(self):
        r = self.run_cli(CLEAN)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        r = self.run_cli("Head\n\nA lede \u2014 here.")
        self.assertEqual(r.returncode, 1)
        self.assertIn("error GTP-HOUSE-NO-DASH 3:", r.stdout)
        self.assertEqual(self.run_cli(CLEAN, "--format", "poem").returncode, 2)
        r = self.run_cli(CLEAN, "--json")
        data = json.loads(r.stdout)
        self.assertEqual({"rule_id", "severity", "message", "line"}, set(data[0]))

    def test_cli_stdin_and_source_and_allow(self):
        r = subprocess.run([sys.executable, str(SCRIPT), "--plain"], input=CLEAN,
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 0)
        with tempfile.TemporaryDirectory() as d:
            s = Path(d) / "src.txt"
            s.write_text("Plan a meeting.", encoding="utf-8")
            r = self.run_cli("Meeting\n\nPlan for 25 minutes.", "--source", str(s))
            self.assertEqual(r.returncode, 1)
            r = self.run_cli("Meeting\n\nPlan for 25 minutes.", "--source", str(s), "--allow", "25")
            self.assertEqual(r.returncode, 0, r.stdout)

    def run_stdin(self, text, *args):
        return subprocess.run([sys.executable, str(SCRIPT), *args], input=text,
                              capture_output=True, text=True)

    def test_stdin_source_marker_splits_draft_and_source(self):
        source = "cost fell 18 percent in January \u2014 good news"
        ok = "Costs fell\n\nCosts fell 18% in January.\n=== SOURCE ===\n" + source + "\n"
        r = self.run_stdin(ok, "--json")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        # The source is not checked as draft: its dash and words are not findings.
        self.assertEqual([f for f in json.loads(r.stdout) if f["severity"] != "info"], [])
        r = self.run_stdin(ok.replace("18%", "19%"), "--json")
        self.assertEqual(r.returncode, 1)
        bad = [f for f in json.loads(r.stdout) if f["rule_id"] == "GTP-HOUSE-FIDELITY-NUMBERS"]
        self.assertEqual([(f["line"], "19" in f["message"]) for f in bad], [(3, True)])

    def test_stdin_marker_with_source_flag_exits_2(self):
        with tempfile.TemporaryDirectory() as d:
            s = Path(d) / "src.txt"
            s.write_text("cost fell 18 percent", encoding="utf-8")
            r = self.run_stdin("Costs fell\n\nCosts fell 18%.\n=== SOURCE ===\ncost fell 18 percent\n",
                               "--source", str(s))
        self.assertEqual(r.returncode, 2)
        self.assertIn("SOURCE", r.stderr)

    def test_stdin_without_marker_has_no_source(self):
        r = self.run_stdin("Costs fell\n\nCosts fell 19% in January.\n")
        self.assertEqual(r.returncode, 0, r.stdout)
        self.assertNotIn("GTP-HOUSE-FIDELITY-NUMBERS", r.stdout)

    def test_help_names_the_marker(self):
        r = self.run_stdin("", "--help")
        self.assertIn("=== SOURCE ===", r.stdout)


CLEAN = (
    "Pump arrives late\n\n"
    "The install moves to Saturday because the crew is short.\n\n"
    "**Why it matters:** Two garden beds stay dry until the new pump runs.\n\n"
    "**The big picture:**\n"
    "- The crew finishes the trench on Friday.\n"
    "- The pump ships separately from the supplier.\n"
    "- Neighbors keep the old hose until then.\n\n"
    "**Go deeper:** The supplier sent the schedule by email."
)


class Clean(unittest.TestCase):
    def test_clean_example_has_no_errors_or_warnings(self):
        f = check(CLEAN, T)
        self.assertGreater(len(CLEAN.split()), T["short_note_max_words"])
        self.assertEqual([x for x in f if x.severity != "info"], [])
        self.assertIn("GTP-INFO-COUNT", ids(f))


LONG_PAD = "\n\n" + W(T["short_note_max_words"])


class FinalFixWave(unittest.TestCase):
    # Item 1: dashes in exact quotes become "-" and "--".
    def test_double_hyphen_in_blockquote_passes(self):
        d = 'Clause quoted\n\nThe clause reads as follows.\n\n> "Notice is due in 30 days -- in writing."'
        self.assertNotIn("GTP-HOUSE-NO-DASH", ids(check(d, T)))

    def test_double_hyphen_in_fenced_block_passes(self):
        d = "Clause quoted\n\nThe clause reads as follows.\n\n```\nSections 3-5 apply -- in full.\n```"
        self.assertNotIn("GTP-HOUSE-NO-DASH", ids(check(d, T)))

    def test_em_dash_in_quote_still_errors(self):
        for d in ("Clause quoted\n\nThe clause reads.\n\n> Notice \u2014 in writing.",
                  "Clause quoted\n\nThe clause reads.\n\n```\nSections 3\u20135 apply.\n```"):
            f = of(check(d, T), "GTP-HOUSE-NO-DASH")
            self.assertEqual([x.severity for x in f], ["error"], d)

    def test_unquoted_double_hyphen_as_before(self):
        d = "Head\n\nThe crew arrives -- on time."
        self.assertNotIn("GTP-HOUSE-NO-DASH", ids(check(d, T)))

    # Item 2: the checker runs on stock macOS Python 3.9.
    def test_runs_on_system_python(self):
        py = Path("/usr/bin/python3")
        if not py.exists():
            self.skipTest("no /usr/bin/python3")
        r = subprocess.run([str(py), str(SCRIPT), "--plain", "--json"], input=CLEAN,
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertTrue(json.loads(r.stdout))

    # Item 3: --plain rejects bold and heading marks.
    def test_plain_warns_on_bold_and_heading(self):
        for d in ("Head\n\nA lede here.\n\n**Why it matters:** Because." + LONG_PAD,
                  "Head\n\nA lede here.\n\n**Why it matters:** Because.",
                  "# Head\n\nA lede here.\n\nWHY IT MATTERS: Because." + LONG_PAD,
                  "# Head\n\nA lede here."):
            f = of(check(d, T, plain=True), "GTP-STYLE-LABEL-BOLD")
            self.assertTrue(f, d)
            self.assertEqual({x.severity for x in f}, {"warn"})

    def test_plain_clean_draft_has_no_bold_warning(self):
        d = "Head\n\nA lede here.\n\nWHY IT MATTERS: Because." + LONG_PAD
        self.assertNotIn("GTP-STYLE-LABEL-BOLD", ids(check(d, T, plain=True)))
        self.assertNotIn("GTP-STYLE-LABEL-BOLD", ids(check(CLEAN, T)))

    # Item 6: common abbreviations do not split a lede.
    def test_more_abbreviations_do_not_split(self):
        for lede in ("The vote is on Dec. 15 at noon.", "We rank No. 1 in the region.",
                     "Acme Corp. signed the deal.", "It costs approx. 40 dollars.",
                     "Smith Co. and Jones Ltd. merged.", "The Sept. 3 launch holds."):
            self.assertNotIn("GTP-STRUCT-LEDE", ids(check("Head\n\n" + lede, T)), lede)

    def test_no_at_sentence_end_still_splits(self):
        f = of(check("Head\n\nWe said no. The vendor left.", T), "GTP-STRUCT-LEDE")
        self.assertEqual(len(f), 1)

    # Item 9: a label line starts a new block; the no-label warning has a line.
    def test_label_line_under_why_is_its_own_block(self):
        d = ("Head\n\nA lede here.\n\n**Why it matters:** One. Two.\n"
             "**By the numbers:** Three. Four." + LONG_PAD)
        self.assertNotIn("GTP-STRUCT-WHY", ids(check(d, T)))

    def test_label_line_under_lede_is_not_lede(self):
        d = "Head\n\nA lede here.\n**Why it matters:** One. Two." + LONG_PAD
        self.assertNotIn("GTP-STRUCT-LEDE", ids(check(d, T)))

    def test_no_label_warning_has_line(self):
        d = ("Brief Weekly\n650 words, 2½ min, 1 item\n\n## " + W(3) + "\n\nA lede."
             + LONG_PAD)
        f = of(check(d, T, fmt="newsletter"), "GTP-STRUCT-WHY")
        self.assertEqual([x.line for x in f], [4])
        f = of(check("Head\n\nA lede." + LONG_PAD, T), "GTP-STRUCT-WHY")
        self.assertEqual([x.line for x in f], [1])

    # Item 10: y to ies plurals.
    def test_weak_word_ies_plural(self):
        d = "Head\n\nThe synergies help. Our core competencies grow."
        self.assertEqual(len(of(check(d, T), "GTP-WORDS-WEAK")), 2)

    # Item 11: an empty draft exits 2.
    def test_empty_draft_exits_2(self):
        for args, stdin in ((["--allow", "25", "draft.md"], ""),
                            ([], "\n=== SOURCE ===\nsome input\n"), ([], "  \n")):
            r = subprocess.run([sys.executable, str(SCRIPT), *args], input=stdin,
                               capture_output=True, text=True)
            self.assertEqual(r.returncode, 2, args)
            self.assertIn("empty", r.stderr)

    def test_help_says_allow_goes_last(self):
        r = subprocess.run([sys.executable, str(SCRIPT), "--help"], capture_output=True, text=True)
        self.assertIn("--allow last", " ".join(r.stdout.split()))


if __name__ == "__main__":
    unittest.main()
