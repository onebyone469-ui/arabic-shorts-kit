import unittest

from arabic_shorts_kit.checker import check_script, estimate_duration

GOOD = """You wake up and your house has no doors!
Every delivery now comes through your window today.
But nobody tells you this part: rain gets in too.
Your neighbors film absolutely everything you do now.
But that's not even the craziest part of it.
A fire means escaping from the second floor window.
Here's exactly how it works: ramps slides window locks.
A burglar can't get in but neither can you.
Suggest the next what-if in the comments, like, share, and subscribe!
"""


class TestChecker(unittest.TestCase):
    def test_good_script_scores_high(self):
        report = check_script(GOOD)
        self.assertTrue(report.hook_ok)
        self.assertTrue(report.cta_ok)
        self.assertGreaterEqual(len(report.reloop_seconds), 2)
        self.assertGreaterEqual(report.score, 80)

    def test_weak_script_flagged(self):
        report = check_script("Today we will talk about houses.\nHouses are nice.\n")
        self.assertFalse(report.hook_ok)
        self.assertFalse(report.cta_ok)
        self.assertLess(report.score, 60)
        self.assertTrue(report.issues)

    def test_empty_script(self):
        report = check_script("  \n\n")
        self.assertEqual(report.score, 0)
        self.assertEqual(report.lines, 0)

    def test_arabic_hook_and_cta(self):
        text = "أنت تصحى وتلاقي بيتك بدون أبواب!\nاقترح الفكرة الجاية بالتعليقات واشترك!\n"
        report = check_script(text)
        self.assertTrue(report.hook_ok)
        self.assertTrue(report.cta_ok)

    def test_estimate_duration(self):
        self.assertAlmostEqual(estimate_duration("one two three four five", 2.5), 2.0)
        with self.assertRaises(ValueError):
            estimate_duration("x", 0)


if __name__ == "__main__":
    unittest.main()
