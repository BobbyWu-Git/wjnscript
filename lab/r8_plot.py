"""Draw the message chart using the original counts."""
from r8_report import *
def plot(stage):
    data=get(D/stage/"result.json")
    n=data["planned"];m=data["summary"]
    m["local"]=get(D/stage/"local.json")["summary"]
    biggest=max(t["written"]+t["read"] for t in m.values())
    lines=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 418" role="img" aria-labelledby="title desc">',
        '<title id="title">What reaches the models</title>',
        '<desc id="desc">Tokens written and read per decision handover. The last row allows the local scripts to see the settled records.</desc>',
        '<rect width="900" height="418" rx="16" fill="#112632"/>',
        '<g font-family="system-ui,sans-serif" fill="#fff">',
        '<text x="27" y="43" font-size="24" font-weight="bold">Tokens per decision handover</text>',
        '<text x="873" y="41" font-size="15" fill="#b4ced9" text-anchor="end">20 jobs · 40 handovers · Sol</text>',
        '<rect x="28" y="65" width="14" height="14" fill="#56dcbc"/><text x="50" y="78" font-size="15">Written</text>',
        '<rect x="134" y="65" width="14" height="14" fill="#78b9ff"/><text x="156" y="78" font-size="15">Read, including notices</text>',
        '<text x="729" y="78" text-anchor="end" font-size="15">Total</text><text x="870" y="78" text-anchor="end" font-size="15">Jobs right</text>']
    for i,(a,d) in enumerate(m.items()):
        y=124+i*49+(18 if i==4 else 0)
        w=d["written"]*440/biggest
        b=d["read"]*440/biggest
        lines += [f'<text x="28" y="{y}" font-size="16">{TITLES[a]}</text>',
            f'<rect x="202" y="{y-14}" width="440" height="16" fill="#274654"/>',
            f'<rect x="202" y="{y-14}" width="{w:.2f}" height="16" fill="#56dcbc"/>',
            f'<rect x="{202+w:.2f}" y="{y-14}" width="{b:.2f}" height="16" fill="#78b9ff"/>',
            f'<text x="729" y="{y}" text-anchor="end" font-size="17">{(d["written"]+d["read"])/n:.3f}</text>',
            f'<text x="870" y="{y}" text-anchor="end" font-size="17">{d["done"]}/20</text>']
    lines+=['<path d="M28 300H870" stroke="#456372" stroke-dasharray="5 3"/>',
            '<text x="28" y="383" font-size="15" fill="#c3dde7">Last row only: both local services can read their own records and route the work without a model.</text>',
            '</g></svg>']
    save(D/"comparison.svg","\n".join(lines))
if __name__=="__main__":plot("new")
