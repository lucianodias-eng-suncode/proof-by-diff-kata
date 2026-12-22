import contextlib
import io
import unittest

from runner.__main__ import katas, language, main, verify


def quiet(*argv):
    out = io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
        code = main(["--lang", "en", *argv])
    return code, out.getvalue()


class RunnerTests(unittest.TestCase):
    def test_every_kata_is_proven(self):
        self.assertEqual(len(katas()), 4)
        for name in katas():
            self.assertEqual(verify(name), (True, True, True), name)

    def test_path_like_kata_names_are_rejected(self):
        self.assertEqual(quiet("explain", "../../etc")[0], 1)

    def test_language(self):
        self.assertEqual(language(env={"LANG": "fr_FR.UTF-8"}), "fr")
        self.assertEqual(language(env={"LANG": "pt_BR.UTF-8"}), "en")
