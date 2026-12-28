"""The pages must match the files: links, pictures and numbers."""
import json
from pathlib import Path
import re
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
PAGES = [p for p in ROOT.rglob("*.md")
         if p.relative_to(ROOT).parts[0] not in ("lab", "scratch", "build", ".venv", "node_modules")]


def anchor(heading):
    kept = re.sub(r"[^\w\- ]", "", heading.strip().lower())
    return kept.replace(" ", "-")


class Pages(unittest.TestCase):
    def test_links(self):
        self.assertGreater(len(PAGES), 12)
        for page in PAGES:
            text = page.read_text(encoding="utf-8")
            found = re.findall(r"\]\(([^)\s]+)\)", text) + re.findall(r'(?:src|srcset|href)="([^"]+)"', text)
            for link in found:
                if re.match(r"https?:", link):
                    continue
                path, _, mark = link.partition("#")
                target = (page.parent / path).resolve() if path else page
                with self.subTest(page=page.name, link=link):
                    self.assertTrue(target.exists())
                    if mark:
                        headings = re.findall(r"^#+ (.+)$", target.read_text(encoding="utf-8"), re.M)
                        self.assertIn(mark, [anchor(h) for h in headings])

    def test_pictures_match_the_records(self):
        result = subprocess.run([sys.executable, "docs/assets/draw.py", "--check"], cwd=ROOT, capture_output=True)
        self.assertEqual(result.returncode, 0, result.stderr.decode())

    def test_talk_numbers_come_from_the_lab(self):
        data = json.loads((ROOT / "talk/result.json").read_bytes())
        if data["round"] != "2":
            self.skipTest("a newer round has its own record")
        table = (ROOT / "lab/general/TABLE.md").read_text(encoding="utf-8", errors="replace")

        def row(name):
            cells = re.search(rf"^\| {name} \|(.+)$", table, re.M)[1].split("|")
            return int(cells[0]), sum(int(c.split("/")[0]) for c in cells[4:7] if "/" in c)
        message, job = (p["rows"] for p in data["panels"])
        normal = sum(row(n)[0] for n in ("normalSol", "normalAstra", "normalHaiku")) / 3
        self.assertEqual(message[0]["tokens"], round(normal))
        self.assertEqual((message[2]["tokens"], message[2]["right"]), row("ultra"))
        self.assertEqual((message[3]["tokens"], message[3]["right"]), row("final"))
        self.assertEqual((message[1]["tokens"], message[1]["right"]), row("english"))
        report = (ROOT / "lab/HANDOVERS.md").read_text(encoding="utf-8")
        for r in job:
            self.assertIn(f"{r['tokens']:,}", report)
