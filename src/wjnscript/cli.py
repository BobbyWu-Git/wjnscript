"""The wjnscript command."""
from pathlib import Path
import sys

from . import __version__

HELP = """\
wjnscript shortens long work logs before an AI reads them.
It runs on your machine, needs no network and never changes your file.

Usage: wjnscript COMMAND FILE [options]

Start here
  demo                         Shorten a built-in example log
  audit FILE [--task TEXT]     Keep the lines that matter, name what was left out
                               Add --stats for counts

Files
  read FILE --lines A-B        Print an outline and only those lines
  read FILE --edit             Print the whole file, byte for byte

Other views
  focus FILE --task TEXT       Rank lines for one question (search only)
  ledger FILE                  Older view, skips repeating rows

Exact archive
  fold FILE [-o STORE]         Save a lossless copy as FILE.wjn, print an outline
  view STORE [--notes]         Print the outline again, --notes keeps more prose
  find STORE TERM...           Search the archive
  fetch STORE @N[:L-H]         Print one block, or some of its lines
  unfold STORE [-o FILE]       Get the original back, byte for byte

Short messages (experiment)
  talk                         Print the text you paste into each agent
  open FILE                    Check one-sentence messages, one per line
                               --rule prints the writing rule for an agent
  encode, decode, check        Read a file or standard input

Handovers (experiment)
  batch SHEETS MAP --log OUT   File up to seven answers per reply, save a record
  bundle RECORD --section N    Print one part of that record in sentences
  capacity OLD NEW LIMIT       Compare two tables, check the total
  plan EVENTS                  Show when to send waiting sheets
  relay PACKETS --log OUT      Check a chain of handovers, print what to deliver
  explain LOG                  Write a saved chain out in full sentences
  resolve FORM --log OUT       Settle one handover from local records alone
  observe OLD NEW RESULT       Report a file change and a test result

  -h, --help                   Show this help
  -V, --version                Show the version

Keep the original log. A shortened view can miss the line you need.
https://github.com/BobbyWu-Git/wjnscript
"""


def notes(argv):
    """The outline with more of the prose kept."""
    from . import fold
    from .notes import retain
    files = [a for a in argv if a != "--notes"]
    if len(files) != 1:
        print("error: view needs one STORE file", file=sys.stderr)
        return 2
    try:
        view = retain(fold.unfold(Path(files[0]).read_bytes()))
        sys.stdout.buffer.write(view.encode() + b"\n")
    except (ValueError, OSError, IndexError, TypeError, KeyError, fold.zlib.error) as err:
        print("error:", err, file=sys.stderr)
        return 1
    return 0


def demo():
    from .audit import render
    raw = Path(__file__).with_name("example.log.txt").read_bytes().decode("utf8")
    view = render(raw)
    sys.stdout.buffer.write(view.encode())
    sys.stdout.flush()
    print(f"\n{len(raw.splitlines())} lines in, {len(view.splitlines())} lines out. "
          "Try your own: wjnscript audit FILE", file=sys.stderr)
    return 0


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    if not args or args[0] in ("-h", "--help", "help"):
        print(HELP, end="")
        return 0
    if args[0] in ("-V", "--version"):
        print("wjnscript", __version__)
        return 0
    name, rest = args[0], args[1:]
    if name == "demo" and not rest:
        return demo()
    if name == "talk" and not rest:
        from .talk import TEXT
        print(TEXT)
        return 0
    if name == "open":
        from .openline import cli
        return cli(rest)
    if name == "read":
        from .read import cli
        return cli(rest)
    if name == "relay":
        from .explain import submit
        return submit(rest)
    if name == "explain":
        from .explain import cli
        return cli(rest)
    if name == "batch":
        from .batch import cli
        return cli(rest)
    if name == "bundle":
        from .bundle import cli
        return cli(rest)
    if name == "capacity":
        from .bundle import capacity
        return capacity(rest)
    if name == "plan":
        from .plan import cli
        return cli(rest)
    if name in ("resolve", "observe"):
        from .resolve import cli
        return cli(args)
    if name == "audit":
        from .audit import cli
        return cli(rest)
    if name == "ledger":
        from .ledger import cli
        return cli(rest)
    if name == "focus":
        from .focus import cli
        return cli(rest)
    if name == "view" and "--notes" in rest:
        return notes(rest)
    if name in ("fold", "unfold", "view", "find", "fetch"):
        from .fold import cli
        return cli(args)
    if name in ("encode", "decode", "check"):
        from .codec import main as codec
        return codec(args)
    print(f"error: unknown command {name!r}. Run wjnscript --help", file=sys.stderr)
    return 2
