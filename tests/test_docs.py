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
        data = json.loads((ROOT / "talk/handover.json").read_bytes())
        new = json.loads((ROOT / data["source"]).read_bytes())
        local = json.loads((ROOT / data["programs"]).read_bytes())["summary"]
        mended = json.loads((ROOT / "lab/round8/diagnostic/result.json").read_bytes())["summary"]
        totals = [*(new["summary"][a] for a in ("normal", "brief", "ultra", "relay")), local]
        self.assertEqual((data["handovers"], data["jobs"]), (new["planned"], len(new["jobs"])))
        page = (ROOT / "talk/README.md").read_text(encoding="utf-8")
        for r, t in zip(data["rows"], totals, strict=True):
            self.assertEqual((r["tokens"], r["right"]), (t["written"] + t["read"], t["done"]), r["label"])
        for t in [*totals, mended]:
            self.assertIn(f"{(t['written'] + t['read']) / new['planned'] + 1e-9:.2f} | {t['done']} of 20 | {t['cli']:,} |", page)
        bound = new["comparison"]["o200k_base"]["bound"]
        self.assertEqual(bound["both"], 2 * new["planned"] + bound["mandatory"])
        proof = (ROOT / "lab/PROOF.md").read_text(encoding="utf-8")
        self.assertIn(f"= {bound['both']}", proof)
        self.assertIn("## Second reading", proof)

    def test_whole_jobs_come_from_the_lab(self):
        data = json.loads((ROOT / "talk/result.json").read_bytes())
        for t, arms in zip(data["tests"], (("normal", "ultra", "wide"), ("normal", "wide")), strict=True):
            lab = json.loads((ROOT / t["source"]).read_bytes())
            self.assertEqual(t["jobs"], len({j["i"] for j in lab["jobs"]}))
            for r, arm in zip(t["rows"], arms, strict=True):
                x = lab["total"][arm]
                self.assertEqual((r["tokens"], r["credits"], r["right"]), (x["cli"], round(x["credits"], 5), x["correct"]))
        front, page, bench = ((ROOT / p).read_text(encoding="utf-8") for p in ("README.md", "talk/README.md", "docs/benchmarks.md"))
        lab = json.loads((ROOT / "lab/round10/new/counts.json").read_bytes())
        for arm in ("normal", "ultra", "bundle", "wide"):
            x = lab["total"][arm]
            each = x["o200k_base"] / (2 * x["sheets"])
            cells = [f"{x['cli'] / 20:,.0f}", f"{x['credits'] / 20:.2f}", f"{x['wakes'] / 20:.1f}", f"{x['correct']} of 20"]
            self.assertIn(" | ".join([f"{each:.2f}", *cells]), page)
            self.assertIn(f"{x['cli']:,}", bench)
            if arm != "bundle":
                self.assertIn(" | ".join([f"{each:.2f}" if each < 1 else f"{each:.1f}", *cells]), front.replace("**", ""))
        jobs = {(j["i"], j["arm"]): j["stats"] for j in lab["jobs"]}
        dearer = [i for i in range(1, 21) if jobs[i, "wide"]["credits"] > jobs[i, "normal"]["credits"]]
        self.assertEqual(dearer, [7, 11])
        self.assertEqual(sum(jobs[i, "wide"]["map"] for i in range(1, 21)), 16)
        total = lab["total"]
        self.assertEqual([round(100 - 100 * total["wide"][k] / total["normal"][k]) for k in ("cli", "credits")], [81, 57])
        review = json.loads((ROOT / "lab/round10/review/counts.json").read_bytes())["total"]
        self.assertEqual([round(100 - 100 * review["wide"][k] / review["normal"][k]) for k in ("cli", "credits")], [33, 44])
        for text in (front, page):
            for word in ("16", "more credits than normal", "44% fewer credits", "Free conversation", "seven sheets at once"):
                self.assertIn(word, text)

    def test_round_9_numbers_come_from_the_lab(self):
        page = (ROOT / "talk/README.md").read_text(encoding="utf-8")
        total = json.loads((ROOT / "lab/round9/new/counts.json").read_bytes())["total"]
        for arm in ("normal", "brief", "ultra", "bundle", "single"):
            x = total[arm]
            self.assertIn(f"{x['o200k_base'] / 80:.2f} | {x['cli'] / 20:,.0f} | {x['credits'] / 20:.2f} | {x['done']} of 20 |", page)

    def test_proof_numbers(self):
        rows = json.loads((ROOT / "lab/round9/finite/verification.json").read_bytes())
        cases = f"{rows['totals']['cases']:,}"
        self.assertEqual(cases, "8,403,829,949,774,376")
        self.assertIn(cases, (ROOT / "talk/README.md").read_text(encoding="utf-8"))
        proof = (ROOT / "lab/PROOF.md").read_text(encoding="utf-8")
        for h in range(1, 6):
            old = [r for r in rows["rows"] if r["horizon"] == h]
            worse, extra = (sum(r[k] for r in old) for k in ("worse", "two"))
            extra -= sum(r["minimum"] for r in old)
            self.assertIn(f"| {h} | {worse:,} | {extra:,} | {sum(r['improved_gap'] for r in old)} |", proof)

    def test_every_trial_is_listed(self):
        page = (ROOT / "docs/trials.md").read_text(encoding="utf-8")
        parts = dict(re.findall(r"^## (.+)\n\n(\d+) rows", page, re.M))
        for name, body in re.findall(r"^## (.+?)\n(.*?)(?=^## |\Z)", page, re.M | re.S):
            if name in parts:
                self.assertEqual(len(re.findall(r"^\| \d+ \|", body, re.M)), int(parts[name]), name)
        self.assertEqual(sum(map(int, parts.values())), 1104)

    def test_coding_messages_come_from_the_lab(self):
        table = json.loads((ROOT / "lab/round17/test/table.json").read_bytes())
        front, bench, release = ((ROOT / p).read_text(encoding="utf-8").replace("**", "")
                                 for p in ("README.md", "docs/benchmarks.md", "docs/releases/v0.9.0.md"))
        arms = [table[a] for a in ("normal", "ultra", "helped", "wjn")]
        for label, x in zip(("Normal English", "Caveman ultra", "Caveman ultra with the same help", "WJNscript"), arms, strict=True):
            self.assertEqual((x["wrong_read"], sum(x["wrong_write"])), ([0, 0, 0], 0))
            for page in (front, release):
                self.assertIn(f"| {label} | {x['form']:,.0f} | 180 of 180 |", page)
        for label, key in (("Written", "wrote"), ("Rules for writing", "write_rules"), ("Read, with rules", "read"), ("Together", "form"),
                           ("A whole run each way, with everything Codex adds", "whole")):
            self.assertIn(f"| {label} | " + " | ".join(f"{x[key]:,.0f}" for x in arms) + " |", bench)
        ultra, ours = table["ultra"], table["wjn"]
        self.assertEqual([round(100 - 100 * ours[k] / ultra[k]) for k in ("form", "whole")], [39, 2])
        self.assertEqual([x["runs_write"] for x in arms], [3, 3, 1, 3])
        self.assertEqual(ours["form_slips"], [22, 22, 22])
        for word in ("not from our language", "only about 2% shorter", "blocked", "22 of the 60"):
            self.assertIn(word, front)

    def test_free_message_numbers_come_from_the_lab(self):
        bench = (ROOT / "docs/benchmarks.md").read_text(encoding="utf-8")
        facts = json.loads((ROOT / "lab/round13/score.json").read_bytes())
        for arm in ("names", "mix"):
            a, b, c = (facts[k] for k in (arm, "ultra", "normal"))
            self.assertIn(f"| {a['both'][0]:,} | {b['both'][0]:,} | {c['both'][0]:,} | {a['right']}, {b['right']}, {c['right']} of 62 |", bench)
        for arm in ("names", "normal", "ultra"):
            self.assertIn(f"{facts[arm]['usage']['cli']:,}", bench)
        coding = json.loads((ROOT / "lab/round17/cost.json").read_bytes())
        for arm in ("words", "ultra", "ultra, same names, stamp and small reads"):
            self.assertIn(f"{coding[arm]['total'][0]:,}", bench)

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
