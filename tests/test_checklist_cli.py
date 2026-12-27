import io
import unittest
from contextlib import redirect_stdout

from arabic_shorts_kit.checklist import PLATFORMS, publish_checklist
from arabic_shorts_kit.cli import main


class TestChecklist(unittest.TestCase):
    def test_each_platform(self):
        for name in PLATFORMS:
            text = publish_checklist(name, title="Demo")
            self.assertIn("- [ ]", text)
            self.assertIn("Demo", text)

    def test_all_and_unknown(self):
        self.assertIn("Snapchat", publish_checklist("all"))
        with self.assertRaises(ValueError):
            publish_checklist("myspace")

    def test_snapchat_limits_present(self):
        text = publish_checklist("snapchat")
        self.assertIn("40 characters", text)
        self.assertIn("160 characters", text)


class TestCli(unittest.TestCase):
    def test_checklist_command(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            code = main(["checklist", "youtube", "--title", "What If?"])
        self.assertEqual(code, 0)
        self.assertIn("What If?", buf.getvalue())

    def test_captions_command(self):
        import tempfile, os
        with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False, encoding="utf-8") as fh:
            fh.write("You wake up!\nNo doors anywhere.\n")
            path = fh.name
        try:
            buf = io.StringIO()
            with redirect_stdout(buf):
                code = main(["captions", path, "--duration", "6"])
            self.assertEqual(code, 0)
            self.assertIn("-->", buf.getvalue())
        finally:
            os.unlink(path)


if __name__ == "__main__":
    unittest.main()
