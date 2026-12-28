"""Read a UTF-8 file with line addresses. Never truncate an edit target."""
from pathlib import Path
import argparse,re,sys

def view(data,first,last,edit=False):
    if edit:return data
    lines=data.splitlines(keepends=True)
    if not 1<=first<=last<=len(lines):raise ValueError("range outside the source")
    heads=[]
    for i,line in enumerate(lines,1):
        text=line.decode("utf8").strip()
        if re.match(r"^(?:#{1,6} |class |def |async def |\[.+\]$)",text):
            heads.append(f"L{i} {text[:90]}")
    if len(heads)>18:heads=heads[:9]+["…"]+heads[-9:]
    intro=[f"Shortened. {len(lines)} lines. Read other lines by number in the original."]
    if heads:intro+=["Outline",*heads]
    intro.append(f"Exact lines {first}-{last}")
    return ("\n".join(intro)+"\n").encode()+b"".join(lines[first-1:last])
def cli(args):
    p=argparse.ArgumentParser(prog="wjnscript read",description=__doc__)
    p.add_argument("file",type=Path)
    g=p.add_mutually_exclusive_group(required=True)
    g.add_argument("--lines",help="inclusive first-last, e.g. 12-22")
    g.add_argument("--edit",action="store_true",help="print the entire file byte for byte")
    a=p.parse_args(args)
    try:
        bounds=(1,1) if a.edit else tuple(map(int,a.lines.split("-")))
        if len(bounds)!=2:raise ValueError("use first-last")
        sys.stdout.buffer.write(view(a.file.read_bytes(),*bounds,edit=a.edit))
    except (OSError,ValueError) as e:
        print("error:",e,file=sys.stderr)
        return 1
    return 0
