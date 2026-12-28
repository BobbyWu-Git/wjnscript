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

    def test_handover_numbers_come_from_the_lab(self):
        data = json.loads((ROOT / "talk/result.json").read_bytes())
        new = json.loads((ROOT / data["source"]).read_bytes())
        local = json.loads((ROOT / data["programs"]).read_bytes())["summary"]
        mended = json.loads((ROOT / "lab/round8/diagnostic/result.json").read_bytes())["summary"]
        totals = [*(new["summary"][a] for a in ("normal", "brief", "ultra", "relay")), local]
        self.assertEqual((data["handovers"], data["jobs"]), (new["planned"], len(new["jobs"])))
        front, page = ((ROOT / p).read_text(encoding="utf-8") for p in ("README.md", "talk/README.md"))
        for r, t in zip(data["rows"], totals, strict=True):
            self.assertEqual((r["tokens"], r["right"]), (t["written"] + t["read"], t["done"]), r["label"])
        for t in [*totals, mended]:
            self.assertIn(f"{(t['written'] + t['read']) / new['planned'] + 1e-9:.2f} | {t['done']} of 20 | {t['cli']:,} |", page)
        for t in (totals[3], local, mended):
            self.assertIn(f"{(t['written'] + t['read']) / new['planned'] + 1e-9:.2f}", front)
        bound = new["comparison"]["o200k_base"]["bound"]
        self.assertEqual(bound["both"], 2 * new["planned"] + bound["mandatory"])
        proof = (ROOT / "lab/PROOF.md").read_text(encoding="utf-8")
        self.assertIn(f"= {bound['both']}", proof)
        self.assertIn("## Second reading", proof)

    def test_job_picture_comes_from_the_lab(self):
        data = json.loads((ROOT / "talk/jobs.json").read_bytes())
        lab = json.loads((ROOT / data["source"]).read_bytes())
        self.assertEqual(data["jobs"], len(lab["jobs"]))
        for r, arm in zip(data["rows"], ("normal", "brief", "full", "ultra", "talk", "both"), strict=True):
            t = lab["totals"][arm]
            self.assertEqual((r["tokens"], r["start"], r["right"]), (t["cli"], t["start"], t["right"]), arm)

    def test_talk_page_matches_the_lab(self):
        page = (ROOT / "talk/README.md").read_text(encoding="utf-8")
        frozen = json.loads((ROOT / "lab/round7/fresh/result.json").read_bytes())["totals"]
        later = [json.loads((ROOT / f"lab/round7/{f}/result.json").read_bytes())["totals"] for f in ("value", "value_read")]
        for t in [*frozen.values(), *later]:
            self.assertIn(f"{t['cli']:,}", page)
            self.assertIn(f"{t['right']} of 20", page)
        ultra = frozen["ultra"]
        for t in (frozen["talk"], frozen["both"], *later):
            self.assertIn(f"{100 * t['strict'] / ultra['strict']:.1f}%", page)
            self.assertIn(f"{100 * t['raw'] / ultra['raw']:.0f}%", page)

    def test_round_2_numbers_come_from_the_lab(self):
        page = (ROOT / "talk/README.md").read_text(encoding="utf-8")
        table = (ROOT / "lab/general/TABLE.md").read_text(encoding="utf-8", errors="replace")

        def row(name):
            cells = re.search(rf"^\| {name} \|(.+)$", table, re.M)[1].split("|")
            return int(cells[0]), [c.split("/")[0].strip() for c in cells[4:7] if "/" in c]
        normal = sum(row(n)[0] for n in ("normalSol", "normalAstra", "normalHaiku")) / 3
        self.assertIn(f"| {round(normal):,} |", page)
        for name in ("english", "ultra", "final"):
            tokens, right = row(name)
            self.assertIn(f"| {tokens:,} | {' | '.join(right)} |", page)
        report = (ROOT / "lab/HANDOVERS.md").read_text(encoding="utf-8")
        for n in ("1,114,180", "139,075", "132,530"):
            self.assertIn(n, page)
            self.assertIn(n, report)
