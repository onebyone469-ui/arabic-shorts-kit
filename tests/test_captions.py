import unittest

from arabic_shorts_kit.captions import caption_timings, to_ass, to_srt


class TestCaptions(unittest.TestCase):
    def test_timings_cover_total_and_are_ordered(self):
        timings = caption_timings(["one two", "three four five six"], total_seconds=10)
        self.assertEqual(len(timings), 2)
        self.assertEqual(timings[0][0], 0.0)
        self.assertAlmostEqual(timings[-1][1], 10.0)
        self.assertLess(timings[0][1], timings[1][1])
        # Longer line gets more time.
        self.assertGreater(timings[1][1] - timings[1][0], timings[0][1] - timings[0][0])

    def test_blank_lines_ignored_and_empty(self):
        self.assertEqual(caption_timings(["", "  "]), [])
        self.assertEqual(to_srt([]), "")

    def test_srt_format(self):
        srt = to_srt(["Hello world", "أهلا بالعالم"], total_seconds=4)
        self.assertIn("1\n00:00:00,000 -->", srt)
        self.assertIn("Hello world", srt)
        self.assertIn("أهلا بالعالم", srt)
        self.assertIn("00:00:04,000", srt)

    def test_ass_karaoke_tags(self):
        ass = to_ass(["Hello brave world"], total_seconds=3)
        self.assertIn("[Events]", ass)
        self.assertIn("Dialogue: 0,0:00:00.00,0:00:03.00", ass)
        self.assertEqual(ass.count("{\\k"), 3)

    def test_invalid_duration(self):
        with self.assertRaises(ValueError):
            caption_timings(["hi"], total_seconds=0)


if __name__ == "__main__":
    unittest.main()
