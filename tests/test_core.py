import unittest

from gojo_skill.core import captions_srt, check_script, split_beats, storyboard, thumbnail

SCRIPT = "বিড়ালটা হঠাৎ কথা বলে উঠল!\nরাফি অবাক হয়ে তাকাল।\nমিনু বলল, মাছ চাই!"


class TestCore(unittest.TestCase):
    def test_split_beats(self):
        self.assertEqual(len(split_beats(SCRIPT)), 3)

    def test_storyboard_timing_continuous(self):
        beats = storyboard(SCRIPT)
        self.assertEqual(beats[0]["start"], 0.0)
        for prev, cur in zip(beats, beats[1:]):
            self.assertEqual(prev["end"], cur["start"])
            self.assertGreaterEqual(cur["duration"], 1.6)

    def test_captions_srt(self):
        srt = captions_srt(SCRIPT)
        self.assertIn("-->", srt)
        self.assertIn("মিনু", srt)

    def test_thumbnail_money_is_green(self):
        self.assertEqual(thumbnail("money")["dominant"], "#00B140")

    def test_thumbnail_unknown_falls_back(self):
        self.assertEqual(thumbnail("zzz")["colour"], "Orange")

    def test_check_empty(self):
        self.assertTrue(check_script(""))

    def test_check_good_script(self):
        self.assertEqual(check_script(SCRIPT), [])


if __name__ == "__main__":
    unittest.main()
