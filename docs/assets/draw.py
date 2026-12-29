"""Draw every picture on the front page from the example log and the result records.

    python docs/assets/draw.py            write the pictures and the README blocks
    python docs/assets/draw.py --check    fail if a picture is out of date

Standard library only. Token counts for the example are stored in counts.json.
If the example or the program changes, run it once with tiktoken installed.
"""
import hashlib
from html import escape
import json
from pathlib import Path
import re
import sys
import textwrap

ROOT = Path(__file__).resolve().parents[2]
HERE = ROOT / "docs/assets"
sys.path.insert(0, str(ROOT / "src"))
from wjnscript import __version__  # noqa: E402
from wjnscript.audit import render  # noqa: E402

SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace"
# One set of pictures for light and dark pages. Each brings its own dark ground,
# because GitHub picks light or dark files by the system, not by the page.
C = dict(card="#0d1117", edge="#3d444d", ink="#f0f6fc", soft="#9198a1", faint="#6e7681",
         mark="#5c4a00", short="#ffd84d", full="#59636e", bad="#ff7b72", panel="#151b23")
MODELS = {"Sol": "GPT-6.2 Sol", "Astra": "GPT-6.3 Astra"}
ALLOWED_LOSS, ALLOWED_SHARE = 2, 20
LINE = "Short messages between AI agents. Short views of long logs."
TRIED = {"Fold": "Fold repeats", "Notes": "Keep all prose", "Focus": "Search first",
         "Ledger": "Keep odd rows", "Audit": "Name the gaps"}


def num(n):
    return f"{n:,}"


class Svg:
    def __init__(self, width, height, title, colors):
        self.w, self.h, self.title, self.c, self.parts = width, height, title, colors, []
        self.pad = 0

    def add(self, s):
        self.parts.append(s)

    def rect(self, x, y, w, h, fill, r=0, stroke=None, extra=""):
        line = f' stroke="{stroke}"' if stroke else ""
        self.add(f'<rect x="{x:g}" y="{y:g}" width="{max(w, 0):.1f}" height="{h:g}" rx="{r:g}" fill="{fill}"{line}{extra}/>')

    def text(self, x, y, s, size=14, fill=None, weight=400, anchor="start", mono=False, extra=""):
        family = f' font-family="{MONO}" xml:space="preserve"' if mono else ""
        bold = f' font-weight="{weight}"' if weight != 400 else ""
        end = f' text-anchor="{anchor}"' if anchor != "start" else ""
        self.add(f'<text x="{x:g}" y="{y:g}" font-size="{size:g}" fill="{fill or self.c["ink"]}"{bold}{end}{family}{extra}>{escape(s)}</text>')

    def line(self, x1, y1, x2, y2, color, width=1, dash=""):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.add(f'<path d="M{x1:g} {y1:g}L{x2:g} {y2:g}" stroke="{color}" stroke-width="{width:g}" fill="none"{d}/>')

    def arrow(self, x1, y1, x2, y2, color):
        self.line(x1, y1, x2, y2, color, 2)
        if x1 == x2:
            self.add(f'<path d="M{x2-5:g} {y2-6:g}L{x2:g} {y2:g}L{x2+5:g} {y2-6:g}" stroke="{color}" stroke-width="2" fill="none"/>')
        else:
            self.add(f'<path d="M{x2-6:g} {y2-5:g}L{x2:g} {y2:g}L{x2-6:g} {y2+5:g}" stroke="{color}" stroke-width="2" fill="none"/>')

    def out(self):
        p, w, h = self.pad, self.w + 2 * self.pad, self.h + 2 * self.pad
        ground = (f'<rect x="{.5 - p}" y="{.5 - p}" width="{w - 1:g}" height="{h - 1:g}" rx="10" '
                  f'fill="{self.c["card"]}" stroke="{self.c["edge"]}"/>\n') if p else ""
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w:g}" height="{h:g}" viewBox="{-p} {-p} {w:g} {h:g}" '
                f'role="img" aria-label="{escape(self.title)}" font-family="{SANS}">\n<title>{escape(self.title)}</title>\n'
                + ground + "\n".join(self.parts) + "\n</svg>\n")


# ---------------------------------------------------------------- the data

def example():
    raw = (ROOT / "examples/release.log.txt").read_bytes().decode("utf-8")
    view = render(raw)
    digest = hashlib.sha256((raw + "\0" + view).encode()).hexdigest()
    store = HERE / "counts.json"
    saved = json.loads(store.read_text()) if store.exists() else {}
    if saved.get("sha256") != digest:
        try:
            import tiktoken
        except ImportError:
            raise SystemExit("The example changed. Install tiktoken==0.14.0 and run this again.")
        encoder = tiktoken.get_encoding("o200k_base")
        saved = dict(sha256=digest, counter="o200k_base", full=len(encoder.encode_ordinary(raw)),
                     short=len(encoder.encode_ordinary(view)))
        store.write_bytes((json.dumps(saved, indent=2) + "\n").encode())
    return raw.splitlines(), view.splitlines(), saved


def rounds():
    """Every test of a shortened work log with two readers. A new record adds a row."""
    found = {}
    for path in sorted((ROOT / "results").glob("*.json")):
        r = json.loads(path.read_bytes())
        m = re.fullmatch(r"R(\d+)([a-z]?)-(exchange|free)", r["suite"])
        if m and r["who"] == "Bobby Wu" and r["model"] in MODELS:
            row = found.setdefault((int(m[1]), m[2]), dict(label=m[1] + m[2], name=r["program"]))
            row[r["model"]] = r
    return [found[k] for k in sorted(found) if all(m in found[k] for m in MODELS)]


def talk_data():
    return json.loads((ROOT / "talk/result.json").read_bytes())


def lost(r):
    return r["right"]["full"] - r["right"]["short"]


def share(r):
    return 100 * r["tokens"]["short"] / r["tokens"]["full"]


# ---------------------------------------------------------------- pictures

def mark(svg, x, y, s, ink, hot, faint):
    """The logo: a log where one line is highlighted."""
    rows = [(0.62, faint), (0.86, faint), (1.0, hot), (0.7, faint)]
    for i, (w, color) in enumerate(rows):
        top = y + i * s * 0.26
        svg.rect(x, top, s * w, s * 0.15, color, s * 0.05)


def banner(c, wide):
    svg = Svg(*((840, 230) if wide else (400, 196)), "WJNscript. " + LINE, c)
    svg.rect(.5, .5, svg.w - 1, svg.h - 1, c["panel"], 10, c["edge"])
    if wide:
        mark(svg, 82, 62, 112, c["ink"], c["short"], c["full"])
        svg.text(232, 126, "WJNscript", 80, weight=700, extra=' letter-spacing="-2"')
        svg.text(236, 168, LINE, 19, c["soft"])
    else:
        mark(svg, 62, 48, 62, c["ink"], c["short"], c["full"])
        svg.text(142, 94, "WJNscript", 46, weight=700, extra=' letter-spacing="-1"')
        for i, part in enumerate(LINE.split(". ")):
            svg.text(200, 136 + i * 23, part.rstrip(".") + ".", 16, c["soft"], anchor="middle")
    return svg


KEEP = re.compile(r"FAILED|^E  |^1 failed|release status|^Build|^Do not|^If checkout")


def hero(c, wide):
    raw, view, count = example()
    title = (f"The same log twice. Left: {len(raw)} lines, {num(count['full'])} tokens. Right: the {len(view)} lines "
             f"WJNscript prints, {num(count['short'])} tokens. The failed test and the warning are still there.")
    svg = Svg(*((840, 432) if wide else (400, 728)), title, c)
    svg.pad = 16
    hit = next(i for i, s in enumerate(raw) if "FAILED" in s)
    before = raw[:5 if wide else 2] + ["⋮"] + raw[hit - (2 if wide else 1):hit + 3]
    before += raw[hit + 3:hit + (5 if wide else 4)] + ["⋮"] + raw[-5:]
    after = []
    for s in view[1:]:
        after += textwrap.wrap(s, 48, subsequent_indent="  ") if s.startswith("[gaps") else [s]

    def card(x, y, w, rows, head, sub, tokens, tone, short):
        h = 40 + len(rows) * 17 + 64
        svg.rect(x + .5, y + .5, w - 1, h - 1, c["panel"], 10, c["edge"])
        svg.text(x + 16, y + 25, head, 14, weight=600)
        svg.text(x + w - 16, y + 25, sub, 13, c["soft"], anchor="end")
        svg.line(x, y + 38, x + w, y + 38, c["edge"])
        for i, s in enumerate(rows):
            top = y + 58 + i * 17
            note = s.startswith("[") or s.startswith("  ") and short
            hot = bool(KEEP.search(s)) and not note
            if hot and not short:
                svg.rect(x + 11, top - 12.5, w - 22, 17, c["mark"])
            svg.text(x + 16, top, s, 12, c["ink"] if hot else c["soft"] if short else c["faint"], mono=True)
        base = y + h - 17
        svg.text(x + 16, base, num(tokens), 34, tone, 700)
        svg.text(x + 24 + len(num(tokens)) * 19, base, "tokens", 16, c["soft"])
        return h

    if wide:
        rows = max(len(before), len(after))
        before += [""] * (rows - len(before))
        after += [""] * (rows - len(after))
        h = card(0, 0, 400, before, "The log", f"{len(raw)} lines", count["full"], c["ink"], False)
        card(440, 0, 400, after, "What the model reads", f"{len(view)} lines", count["short"], c["ink"], True)
        svg.arrow(408, h / 2, 431, h / 2, c["short"])
        svg.h = h
    else:
        h = card(0, 0, 400, before, "The log", f"{len(raw)} lines", count["full"], c["ink"], False)
        svg.arrow(200, h + 5, 200, h + 27, c["short"])
        svg.h = h + 34 + card(0, h + 34, 400, after, "What the model reads", f"{len(view)} lines", count["short"], c["ink"], True)
    return svg


def against(r, base):
    d = 100 * r["tokens"] / base["tokens"] - 100
    return "0.0%" if abs(d) < .05 else f"{'+' if d > 0 else '−'}{abs(d):.1f}%"


def less(t, base, kind):
    return f"{100 - 100 * t[kind] / base[kind]:.0f}% fewer"


def talk(c, wide):
    """Whole jobs with handovers. Draws what talk/result.json holds."""
    data = talk_data()
    tests = data["tests"]
    top = max(r["tokens"] / t["jobs"] for t in tests for r in t["rows"])
    say = []
    for t in tests:
        base = t["rows"][0]
        say.append(f"{t['name']}, {t['jobs']} jobs. " + ". ".join(
            f"{r['label']}: {num(round(r['tokens'] / t['jobs'] + 1e-6))} tokens and {r['credits'] / t['jobs']:.2f} credits per job, "
            f"{r['right']} of {t['jobs']} jobs right" for r in t["rows"])
            + f". That is {less(t['rows'][-1], base, 'tokens')} tokens and {less(t['rows'][-1], base, 'credits')} credits than normal")
    title = (f"Round {data['round']}, whole jobs on {data['model']}, every token counted. " + ". ".join(say)
             + ". On 16 of the 20 jobs a program did the filing. Two of them cost more credits than normal.")
    svg = Svg(*((840, 384) if wide else (400, 512)), title, c)
    svg.rect(.5, .5, svg.w - 1, svg.h - 1, c["card"], 10, c["edge"])
    svg.text(20, 34, "One agent hands work to another: all tokens per job", 18 if wide else 14, weight=700)
    svg.text(20, 57 if wide else 55, f"New invented jobs on {data['model']}, everything counted." if wide else f"New invented jobs, {data['model']}", 13, c["soft"])
    x0, room, step = (134, 340, 34) if wide else (20, 215, 48)
    y = 92 if wide else 84
    for k, t in enumerate(tests):
        base = t["rows"][0]
        if k:
            svg.line(16, y - 26, svg.w - 16, y - 26, c["edge"])
        svg.text(20, y, f"{t['name']}, {t['jobs']} jobs", 14 if wide else 13, weight=600)
        if wide:
            svg.text(716, y, "Credits", 13, c["soft"], anchor="end")
            svg.text(820, y, "Jobs right", 13, c["soft"], anchor="end")
        y += 14 if wide else 20
        for r in t["rows"]:
            ours = r.get("ours", False)
            ink, bold = (c["ink"], 600) if ours else (c["soft"], 400)
            v = r["tokens"] / t["jobs"]
            good = f"{r['right']} of {t['jobs']}"
            price = f"{r['credits'] / t['jobs']:.2f}"
            bar, size = room * v / top, 14 if wide else 13
            if wide:
                svg.text(20, y + 15, r["label"], 14, ink, bold)
                svg.text(716, y + 15, price, 14, ink, bold, "end")
                svg.text(820, y + 15, good, 14, ink, bold, "end")
                line = y
            else:
                svg.text(20, y + 5, r["label"], 13, ink, bold)
                svg.text(380, y + 5, f"{price} credits, {good} right", 12.5, ink, bold, "end")
                line = y + 11
            svg.rect(x0, line, bar, 20, c["short"] if ours else c["full"], 3)
            svg.text(x0 + bar + 9, line + 15, num(round(v + 1e-6)), size, ink, bold)
            if ours:
                svg.text(x0 + bar + 9 + len(num(round(v + 1e-6))) * (8.6 if wide else 8) + 6, line + 15,
                         less(r, base, "tokens"), size, c["short"], 600)
            y += step
        y += 42 if wide else 34
    y -= 14 if wide else 12
    svg.line(16, y - 24, svg.w - 16, y - 24, c["edge"])
    notes = (["On 16 of the 20 jobs a program did the filing, so no second agent was needed. Two jobs cost more credits than normal."] if wide
             else ["On 16 of the 20 jobs a program did the filing.", "Two jobs cost more credits than normal."])
    for n in notes:
        svg.text(20, y, n, 13, c["soft"])
        y += 19
    svg.h = y - 3 if wide else y - 4
    svg.parts[0] = svg.parts[0].replace(f'height="{383 if wide else 511}"', f'height="{svg.h - 1}"')
    return svg


def handover(c, wide):
    """Round 8, tokens per handover. Draws what talk/handover.json holds."""
    data = json.loads((ROOT / "talk/handover.json").read_bytes())
    jobs, count = data["jobs"], data["handovers"]
    agents = [r for r in data["rows"] if not r.get("programs")]
    programs = [r for r in data["rows"] if r.get("programs")]
    each = {r["label"]: r["tokens"] / count + 1e-9 for r in data["rows"]}  # 1.575 prints as 1.58
    goal = each["Caveman ultra"] / 10
    title = (f"Round {data['round']}, tokens per handover, written plus read, instructions not counted. {jobs} new jobs, {count} handovers. "
             + ". ".join(f"{r['label']}: {each[r['label']]:.2f}, {r['right']} of {jobs} jobs right" for r in agents)
             + f". The goal was {goal:.2f}, a tenth of Caveman ultra. When the facts are already on the machine and programs hand over: "
             + ", ".join(f"{each[r['label']]:.2f}, {r['right']} of {jobs} jobs right" for r in programs) + ".")
    svg = Svg(*((840, 372) if wide else (400, 446)), title, c)
    svg.rect(.5, .5, svg.w - 1, svg.h - 1, c["card"], 10, c["edge"])
    svg.text(20, 34, "Tokens per handover", 18, weight=700)
    if wide:
        svg.text(20, 57, f"Written by one agent plus read by the other. {jobs} new jobs, {count} handovers. Instructions not counted.", 13, c["soft"])
        x0, room, y, step = 150, 500, 104, 36
    else:
        svg.text(20, 55, "Written by one agent plus read by the other.", 13, c["soft"])
        svg.text(20, 73, f"{jobs} new jobs, {count} handovers. No instructions.", 13, c["soft"])
        x0, room, y, step = 20, 270, 112, 52
    top = max(each.values())

    def head(y, s):
        svg.text(20, y, s, 13, c["ink"], 600)
        if wide:
            svg.text(820, y, "Jobs right", 13, c["soft"], anchor="end")

    def row(y, r):
        ours, v = r.get("ours", False), each[r["label"]]
        ink, bold = (c["ink"], 600) if ours else (c["soft"], 400)
        good = f"{r['right']} of {jobs}" + ("" if wide else " right")
        tone = c["bad"] if r["right"] < agents[0]["right"] else ink
        svg.text(20, y + (15 if wide else 10), r["label"], 14, ink, bold)
        svg.text(svg.w - 20, y + (15 if wide else 10), good, 14 if wide else 13, tone, bold, "end")
        bar = y if wide else y + 17
        svg.rect(x0, bar, room * v / top, 20, c["short"] if ours else c["full"], 3)
        svg.text(x0 + room * v / top + 9, bar + 15, f"{v:.2f}" if ours else f"{v:.1f}", 14, ink, bold)

    head(y - 12, "Agent to agent")
    for i, r in enumerate(agents):
        row(y + i * step, r)
    ours = next(i for i, r in enumerate(agents) if r.get("ours"))
    line, at = y + ours * step + (0 if wide else 17), x0 + room * goal / top
    svg.line(at, line - 3, at, line + 23, c["card"], 4)
    svg.line(at, line - 3, at, line + 23, c["ink"], 1.5)
    svg.text(x0 + room * each[agents[ours]["label"]] / top + 52, line + 15, f"goal {goal:.2f}, missed", 13, c["bad"])
    y += len(agents) * step + (4 if wide else 2)
    svg.line(16, y, svg.w - 16, y, c["edge"])
    head(y + 26, "The facts are already on the machine, so programs hand over" if wide else "Facts already on the machine")
    y += 40 if wide else 46
    for i, r in enumerate(programs):
        row(y + i * step, r)
    svg.text(20, y + len(programs) * step + (8 if wide else 10),
             "Agents are woken for warnings only. No agent decides anything here." if wide else "Agents are woken for warnings only.", 13, c["soft"])
    return svg


def jobs(c, wide):
    """Round 7: whole jobs, everything counted. Draws what talk/jobs.json holds."""
    data = json.loads((ROOT / "talk/jobs.json").read_bytes())
    rows, jobs = data["rows"], data["jobs"]
    base = rows[0]
    title = (f"Round {data['round']}: {jobs} small jobs, every token counted. "
             + ". ".join(f"{r['label']}: {num(r['tokens'])} tokens"
                         + ("" if r is base else f", {against(r, base)} against normal")
                         + f", {r['right']} of {jobs} jobs right" for r in rows)
             + ". Almost all of each total is what the agent app loads at every start.")
    svg = Svg(*((840, 112 + 36 * len(rows) + 14) if wide else (400, 128 + 56 * len(rows) + 6)), title, c)
    svg.rect(.5, .5, svg.w - 1, svg.h - 1, c["card"], 10, c["edge"])
    svg.text(20, 34, f"{jobs} small jobs, every token counted", 18, weight=700)
    keys = ((c["full"], "Loaded by the agent app at every start"), (c["short"], "Everything else: instructions, files, messages"))
    x, y = 20, 58
    for color, name in keys:
        svg.rect(x, y - 10, 12, 12, color, 2)
        svg.text(x + 19, y, name, 13, c["soft"])
        if wide:
            x += 290
        else:
            y += 21
    top = max(r["tokens"] for r in rows)

    def bar(x, y, room, r):
        a = room * r["start"] / top
        svg.rect(x, y, a, 20, c["full"], 2)
        svg.rect(x + a + 1.5, y, room * r["tokens"] / top - a - 1.5, 20, c["short"], 2)

    if wide:
        svg.text(634, 92, "Tokens", 13, c["soft"], anchor="end")
        svg.text(730, 92, "vs. normal", 13, c["soft"], anchor="end")
        svg.text(820, 92, "Jobs right", 13, c["soft"], anchor="end")
    for i, r in enumerate(rows):
        ours = r.get("ours", False)
        ink, bold = (c["ink"], 600) if ours else (c["soft"], 400)
        good = f"{r['right']} of {jobs}"
        change = "" if r is base else against(r, base)
        if wide:
            y = 104 + i * 36
            svg.text(20, y + 15, r["label"], 14, ink, bold)
            bar(134, y, 410, r)
            svg.text(634, y + 15, num(r["tokens"]), 14, ink, bold, "end")
            svg.text(730, y + 15, change, 14, ink, bold, "end")
            svg.text(820, y + 15, good, 14, ink, bold, "end")
        else:
            y = 112 + i * 56
            svg.text(20, y + 10, r["label"], 14, ink, bold)
            svg.text(380, y + 10, good + " right", 13, ink, bold, "end")
            bar(20, y + 18, 214, r)
            svg.text(312, y + 33, num(r["tokens"]), 14, ink, bold, "end")
            svg.text(380, y + 33, change, 14, ink, bold, "end")
    return svg


def latest():
    return rounds()[-1]


def verdict(r):
    n = lost(r)
    if n <= 0:
        return "none lost" if n == 0 else f"{-n} gained"
    return f"{n} lost" + ("" if n <= ALLOWED_LOSS else f", {ALLOWED_LOSS} allowed")


def numbers(c, wide):
    row = latest()
    say = "; ".join(f"{m} {num(row[m]['tokens']['full'])} to {num(row[m]['tokens']['short'])} tokens and "
                    f"{row[m]['right']['full']} to {row[m]['right']['short']} right answers of {row[m]['questions']}, "
                    f"{verdict(row[m])}" for m in MODELS)
    title = f"Round {row['label']}, full log to short view. {say}."
    svg = Svg(*((840, 300) if wide else (400, 592)), title, c)
    svg.rect(.5, .5, svg.w - 1, svg.h - 1, c["card"], 10, c["edge"])
    top = max(row[m]["tokens"]["full"] for m in MODELS)

    def bars(x, y, room, r, kind):
        full, short = r[kind]["full"], r[kind]["short"]
        scale = top if kind == "tokens" else r["questions"]
        for i, (label, v, color) in enumerate((("Full log", full, c["full"]), ("WJNscript", short, c["short"]))):
            line = y + i * 34
            svg.text(x, line + 15, label, 14, c["soft"])
            svg.rect(x + 84, line, room * v / scale, 20, color, 3)
            end = x + 84 + room * v / scale
            if kind == "right" and i and full > short:
                svg.rect(end + 2, line, max(room * (full - short) / scale - 2, 2), 20, c["bad"], 1)
                end = x + 84 + room * full / scale
            svg.text(end + 8, line + 15, num(v), 14, weight=600)
        if kind == "tokens":
            svg.text(x + 84, y + 84, f"{100 - share(r):.0f}% fewer", 14, weight=600)
        else:
            n = lost(r)
            svg.text(x + 84, y + 84, verdict(r), 14, c["bad"] if n > ALLOWED_LOSS else c["ink"], 600)

    if wide:
        svg.text(110, 32, "Tokens, questions and answers included", 14, c["soft"])
        svg.text(500, 32, f"Right answers out of {row['Sol']['questions']}", 14, c["soft"])
        for i, m in enumerate(MODELS):
            y = 58 + i * 122
            if i:
                svg.line(20, y - 18, 820, y - 18, c["edge"])
            svg.text(20, y + 15, m, 18, weight=700)
            bars(110, y, 215, row[m], "tokens")
            bars(500, y, 190, row[m], "right")
    else:
        for i, m in enumerate(MODELS):
            y = 34 + i * 292
            if i:
                svg.line(16, y - 26, 384, y - 26, c["edge"])
            svg.text(16, y, m, 18, weight=700)
            svg.text(16, y + 24, "Tokens, questions and answers included", 13, c["soft"])
            bars(16, y + 36, 205, row[m], "tokens")
            svg.text(16, y + 148, f"Right answers out of {row[m]['questions']}", 13, c["soft"])
            bars(16, y + 160, 220, row[m], "right")
    return svg


def history(c, wide):
    rows = rounds()
    title = ("Every work-log round. Goal: at most 20% of the tokens and at most 2 answers lost per reader. "
             + " ".join(f"Round {r['label']} {r['name']}: " + ", ".join(
                 f"{m} {share(r[m]):.0f}% and " + (f"{lost(r[m])} lost" if lost(r[m]) >= 0 else f"{-lost(r[m])} gained") for m in MODELS) + "." for r in rows))
    step = 58
    svg = Svg(840 if wide else 400, 92 + step * len(rows) + 8, title, c)
    svg.rect(.5, .5, svg.w - 1, svg.h - 1, c["card"], 10, c["edge"])
    x0, x1 = (190, 540) if wide else (100, 262)
    w0, w1 = (270, 210) if wide else (100, 82)
    size = 14 if wide else 12
    worst = max(max(lost(r[m]) for m in MODELS) for r in rows)
    svg.text(x0, 30, "Tokens kept", size, weight=600)
    svg.text(x1, 30, "Answers lost of 200" if wide else "Answers lost", size, weight=600)
    svg.text(x0, 49, "goal 20% or less", size - 1, c["soft"])
    svg.text(x1, 49, "goal 2 or fewer", size - 1, c["soft"])
    bottom = 72 + step * len(rows)
    for x in (x0 + w0 * ALLOWED_SHARE / 100, x1 + w1 * ALLOWED_LOSS / worst):
        svg.line(x, 58, x, bottom, c["ink"], 1, "3 3")
    halo = f' stroke="{c["card"]}" stroke-width="5" paint-order="stroke"'
    for i, r in enumerate(rows):
        y = 78 + i * step
        if i:
            svg.line(16, y - 11, svg.w - 16, y - 11, c["edge"])
        if wide:
            svg.text(20, y + 15, f"Round {r['label']}", 14, weight=600)
            svg.text(20, y + 34, TRIED.get(r["name"], r["name"]), 13, c["soft"])
        else:
            svg.text(14, y + 11, f"Round {r['label']}", 12, weight=600)
            svg.text(14, y + 28, TRIED.get(r["name"], r["name"]), 11, c["soft"])
        for j, m in enumerate(MODELS):
            line = y + j * 20
            if wide:
                svg.text(136, line + 12, m, 12, c["soft"])
            kept, gone = share(r[m]), lost(r[m])
            new = r is rows[-1]
            svg.rect(x0, line, w0 * kept / 100, 14, c["short"] if new else c["full"], 2)
            svg.text(x0 + w0 * kept / 100 + 6, line + 12, f"{kept:.0f}%", 12, extra=halo)
            svg.rect(x1, line, w1 * max(gone, 0) / worst, 14, (c["bad"] if gone > ALLOWED_LOSS else c["short"]) if new else c["full"], 2)
            svg.text(x1 + w1 * max(gone, 0) / worst + 6, line + 12, str(gone) if gone >= 0 else f"{-gone} gained", 12, extra=halo)
    if not wide:
        svg.h += 22
        svg.parts[0] = svg.parts[0].replace(f'height="{svg.h - 23}"', f'height="{svg.h - 1}"')
        svg.text(14, svg.h - 12, "Upper bar Sol, lower bar Astra", 12, c["soft"])
    return svg


STEPS = [("Read the log", "Your file stays", "as it is on disk"),
         ("Spot the routine", "Rows with the same", "shape, over and over"),
         ("Keep the rest", "Odd rows, warnings,", "stated limits"),
         ("Name the gaps", "How many lines went,", "which values they had")]


def how(c, wide):
    title = "How it works: " + ". ".join(" ".join(s) for s in STEPS) + ". If the model needs a hidden line, it opens the original."
    svg = Svg(*((840, 176) if wide else (400, 424)), title, c)
    svg.pad = 16
    for i, (head, a, b) in enumerate(STEPS):
        x, y, w, h = (i * 216, 0, 192, 112) if wide else (0, i * 90, 400, 70)
        svg.rect(x + .5, y + .5, w - 1, h - 1, c["panel"], 10, c["edge"])
        svg.rect(x + 14, y + 14, 24, 24, c["short"], 12)
        svg.text(x + 26, y + 31, str(i + 1), 14, "#1f2328", 700, "middle")
        svg.text(x + 48, y + 32, head, 15, weight=600)
        if wide:
            svg.text(x + 14, y + 65, a, 14, c["soft"])
            svg.text(x + 14, y + 86, b, 14, c["soft"])
            if i < 3:
                svg.arrow(x + 196, 56, x + 212, 56, c["faint"])
        else:
            svg.text(x + 48, y + 54, a + " " + b, 13, c["soft"])
            if i < 3:
                svg.arrow(200, y + 73, 200, y + 87, c["faint"])
    if wide:
        svg.add(f'<path d="M744 118V146H96V121" stroke="{c["faint"]}" stroke-width="2" stroke-dasharray="4 4" fill="none"/>')
        svg.add(f'<path d="M91 127L96 121L101 127" stroke="{c["faint"]}" stroke-width="2" fill="none"/>')
        svg.text(420, 169, "Need a hidden line? Open the original at that line number.", 14, c["soft"], anchor="middle")
    else:
        svg.text(200, 372, "Need a hidden line?", 13, c["soft"], anchor="middle")
        svg.text(200, 392, "Open the original at that line number.", 13, c["soft"], anchor="middle")
        svg.h = 402
    return svg


def terminal(_, wide):
    """The known miss, as the command prints it."""
    name = "examples/missed-value.log.txt"
    view = render((ROOT / name).read_bytes().decode("utf-8")).splitlines()
    c = C
    rows = []
    for s in [f"Full text: {name}"] + view:
        kind = "hot" if s.startswith("[gaps") or "limit" in s and "ms" in s else "note" if s.startswith(("[", "Full", "SHORT")) else ""
        rows += [(t, kind) for t in textwrap.wrap(s, 100 if wide else 50, subsequent_indent="  ")]
    svg = Svg(840 if wide else 400, 78 + len(rows) * 18, f"Recording of wjnscript audit {name}. " + " ".join(view[1:]), c)
    # Starts with everything on screen, holds it, then plays the run again.
    cycle, hold = 16, 11.5
    style = []
    for i in range(len(rows)):
        back = 100 * (hold + 1.2 + i * .12) / cycle
        style.append(f"@keyframes k{i}{{0%,{100 * hold / cycle:.1f}%{{opacity:1}}{100 * hold / cycle + .1:.1f}%,{back:.1f}%{{opacity:0}}{back + .1:.1f}%,100%{{opacity:1}}}}"
                     f".k{i}{{animation:k{i} {cycle}s linear infinite}}")
    svg.add("<style>" + "".join(style) + "@media (prefers-reduced-motion:reduce){text{animation:none!important}}</style>")
    svg.rect(.5, .5, svg.w - 1, svg.h - 1, c["card"], 10, c["edge"])
    for i in range(3):
        svg.add(f'<circle cx="{20 + i * 18}" cy="19" r="5" fill="{c["edge"]}"/>')
    svg.text(16, 54, f"$ wjnscript audit {name}", 13 if wide else 12, weight=600, mono=True)
    for i, (s, kind) in enumerate(rows):
        color = {"note": c["soft"], "hot": c["short"]}.get(kind, c["ink"])
        svg.text(16, 78 + i * 18, s, 13 if wide else 12, color, mono=True, extra=f' class="k{i}"')
    return svg


def social(_, wide):
    raw, view, count = example()
    c = C
    svg = Svg(1280, 640, "WJNscript. Short messages between agents. Short views of long logs.", c)
    svg.rect(0, 0, 1280, 640, c["card"])
    mark(svg, 84, 84, 84, c["ink"], c["short"], c["full"])
    svg.text(196, 146, "WJNscript", 72, weight=700, extra=' letter-spacing="-2"')
    svg.text(84, 268, "Short messages between agents.", 58, weight=600)
    svg.text(84, 338, "Short views of long logs.", 58, weight=600)
    svg.text(84, 440, "Our example log", 30, c["soft"])
    svg.text(84, 498, num(count["full"]), 56, c["soft"], 700)
    svg.arrow(252, 479, 306, 479, c["short"])
    svg.text(330, 498, num(count["short"]), 56, c["short"], 700)
    svg.text(442, 498, "tokens", 32, c["soft"])
    svg.text(84, 566, "Every trial is public, the failed ones too.", 32, c["soft"])
    return svg


def badge(left, right, color):
    a, b = 14 + len(left) * 6.6, 14 + len(right) * 6.8
    w = round(a + b)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="22" viewBox="0 0 {w} 22" role="img" aria-label="{left}: {right}">'
            f'<title>{left}: {right}</title><rect width="{w}" height="22" rx="4" fill="#3d444d"/>'
            f'<path d="M{a:.0f} 0h{w - a - 4:.0f}a4 4 0 0 1 4 4v14a4 4 0 0 1-4 4h-{w - a - 4:.0f}z" fill="{color}"/>'
            f'<g font-family="{SANS}" font-size="12" text-anchor="middle"><text x="{a / 2:.1f}" y="15" fill="#ffffff">{left}</text>'
            f'<text x="{a + (w - a) / 2:.1f}" y="15" fill="#1f2328" font-weight="600">{right}</text></g></svg>\n')


# ---------------------------------------------------------------- files

def picture(name, alt):
    return "\n".join(["<p>", "<picture>",
                      f'  <source media="(max-width: 600px)" srcset="docs/assets/{name}-phone.svg">',
                      f'  <img src="docs/assets/{name}.svg" width="100%" alt="{escape(alt)}">', "</picture>", "</p>"])


def build():
    files = {}
    alts = {}
    for name, make in (("banner", banner), ("talk", talk), ("hero", hero), ("numbers", numbers), ("rounds", history), ("how", how)):
        svg = make(C, True)
        alts[name] = svg.title
        files[f"{name}.svg"] = svg.out()
        files[f"{name}-phone.svg"] = make(C, False).out()
    files["handover.svg"] = handover(C, True).out()
    files["handover-phone.svg"] = handover(C, False).out()
    files["jobs.svg"] = jobs(C, True).out()
    files["jobs-phone.svg"] = jobs(C, False).out()
    files["terminal.svg"] = terminal(None, True).out()
    files["terminal-phone.svg"] = terminal(None, False).out()
    files["social.svg"] = social(None, True).out()
    gold = "#ffd84d"
    files["badge-release.svg"] = badge("release", "v" + __version__, gold)
    files["badge-python.svg"] = badge("python", "3.10+", gold)
    files["badge-dependencies.svg"] = badge("dependencies", "none", gold)
    files["badge-license.svg"] = badge("license", "MIT", gold)

    row = latest()
    a, b = row["Sol"], row["Astra"]
    client = {m: json.loads((ROOT / "results" / f"r{row['label']}-client-{row['name'].lower()}-{m.lower()}.json").read_bytes())
              for m in MODELS}
    passed = [m for m in MODELS if lost(row[m]) <= ALLOWED_LOSS and share(row[m]) <= ALLOWED_SHARE]
    outcome = ("Both readers made it." if len(passed) == 2 else "Neither reader made it." if not passed
               else f"{passed[0]} made it, {next(m for m in MODELS if m not in passed)} did not.")
    blocks = {name: picture(name, alts[name]) for name in alts}
    blocks["result"] = (
        f"Ten invented logs, {a['questions']} questions. Sol and Astra are {MODELS['Sol']} and {MODELS['Astra']}, the models "
        f"behind OpenAI's Codex. Each answered once from the full log and once from the short view.\n\n"
        f"The goal is at most {ALLOWED_SHARE}% of the tokens and at most two lost answers per reader. **{outcome}** "
        f"A second set to confirm this is incomplete.")
    blocks["bill"] = (
        f"**Your total falls less than the log does.** The Codex app adds its own instructions to every request. "
        f"With those counted, Sol used {100 - share(client['Sol']):.0f}% fewer tokens and Astra "
        f"{100 - share(client['Astra']):.0f}% fewer.")
    paste = (ROOT / "talk/paste.txt").read_text(encoding="utf-8").strip()
    blocks["paste"] = "```text\n" + "\n".join(textwrap.wrap(paste, 88)) + "\n```"
    return files, blocks


def fill(text, blocks):
    for name, body in blocks.items():
        pattern = rf"(<!-- {name}:start -->\n).*?(\n?<!-- {name}:end -->)"
        text, n = re.subn(pattern, lambda m: m[1] + body + "\n" + m[2].lstrip("\n"), text, flags=re.S)
        if n != 1:
            raise SystemExit(f"README.md needs one {name} block")
    return text


def main():
    files, blocks = build()
    readme = ROOT / "README.md"
    old = readme.read_text(encoding="utf-8")
    new = fill(old, blocks)
    if "--check" in sys.argv[1:]:
        stale = [n for n, s in files.items() if not (HERE / n).exists() or (HERE / n).read_text(encoding="utf-8") != s]
        if stale or old != new:
            raise SystemExit("Out of date: " + ", ".join(stale + ["README.md"] * (old != new)) + "\nRun python docs/assets/draw.py")
        print(f"{len(files)} pictures match the records")
        return
    for name, s in files.items():
        (HERE / name).write_bytes(s.encode())
    readme.write_bytes(new.encode())
    print(f"Wrote {len(files)} pictures and {len(blocks)} README blocks")


if __name__ == "__main__":
    main()
