"""The open line: what it takes, what it refuses, and the 40 lines a model wrote in round 37."""
import json
import re
import unittest
from pathlib import Path
import wjnopen


class OpenLine(unittest.TestCase):
    def test_text_comes_back_letter_for_letter(self):
        for text in ("new ref, re-render. useMemo", "a: b: c", "\u65b0\u53c3\u7167 `x`", "Do not delete the key. Ask first."):
            for verb in wjnopen.VERBS:
                self.assertEqual(wjnopen.parse(wjnopen.line(verb, text)), (verb, text))

    def test_bad_lines_are_refused(self):
        for bad in ("", "bug", "bug:", "bug: ", "bug:x", "Bug: x", "hello: x", "bug x: y", "bug:  x", "bug: x ", "bug: a\nb", "bug: a\rb", "bug: a\u2028b"):
            with self.subTest(bad), self.assertRaises(ValueError):
                wjnopen.parse(bad)

    def test_a_bad_line_is_named_and_stops_the_file(self):
        self.assertEqual(wjnopen.check("bug: a\r\n\nnote: b\n"), [("bug", "a"), ("note", "b")])
        with self.assertRaisesRegex(ValueError, "line 2"):
            wjnopen.check("bug: a\nhello\n")
        with self.assertRaises(ValueError):
            wjnopen.check("\n")

    def test_the_rule_names_every_word(self):
        for verb in wjnopen.VERBS:
            self.assertRegex(wjnopen.RULE, rf"\b{verb}\b")

    def test_every_line_the_model_wrote(self):
        seen = 0
        for name in ("write-open-1", "write-open-2"):
            reply = json.loads((Path(__file__).parent / f"round19/runs/{name}.json").read_bytes())["answer"][-1]
            for text in re.findall(r"^\d+\. (.+)$", reply, re.M):
                wjnopen.parse(text)
                seen += 1
        self.assertEqual(seen, 40)


if __name__ == "__main__":
    unittest.main()
