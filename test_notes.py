import contextlib
import io
import os
import tempfile
import unittest
from unittest import mock

import notes


class NotesTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.addCleanup(os.chdir, os.getcwd())
        os.chdir(folder.name)

    def run_cli(self, *args):
        output = io.StringIO()
        with mock.patch("sys.argv", ["notes.py", *args]), contextlib.redirect_stdout(output):
            notes.main()
        return output.getvalue()

    def test_list_keeps_a_hash_that_belongs_to_the_title(self):
        self.run_cli("new", "#1 priority")
        self.assertIn("#1 priority", self.run_cli("list"))

    def test_list_survives_an_empty_note_file(self):
        self.run_cli("new", "Shopping")
        (notes.NOTES_DIR / "blank.md").write_text("")
        output = self.run_cli("list")
        self.assertIn("blank", output)
        self.assertIn("Shopping", output)


if __name__ == "__main__":
    unittest.main()
