"""An accessible figure for the whole-job, coordination and setup-free views."""
from r7_tables import *
def figure(stage):
    values=get(ROOT/stage/"result.json")["totals"]
    groups=[("Whole job","cli","All client tokens"),("Coordination","strict","Includes every paste"),("Without paste","raw","Same orders and messages")]
    ref=values["ultra"]
    lines=['<svg viewBox="0 0 940 408" xmlns="http://www.w3.org/2000/svg" role="img" aria-labelledby="title desc">',
           '<title id="title">Tokens compared with Caveman ultra</title>',
           '<desc id="desc">Each column is relative to the corresponding Caveman ultra count. Whole jobs include files and client overhead. Coordination excludes source attachments. The final column removes the style instructions.</desc>',
           '<rect width="940" height="408" fill="#112632" rx="16"/>',
           '<g font-family="system-ui,sans-serif" fill="#ffffff">',
           '<text x="27" y="42" font-size="22" font-weight="bold">For every 100 tokens used by Caveman ultra</text>',
           f'<text x="908" y="41" text-anchor="end" font-size="15" fill="#b4ced9">{values["normal"]["n"]} synthetic jobs · Sol</text>']
    for j,(name,key,desc) in enumerate(groups):
        base=190+j*247
        lines += [f'<text x="{base}" y="83" font-weight="bold" font-size="16">{name}</text>',
                  f'<text x="{base}" y="104" fill="#b4ced9" font-size="13">{desc}</text>']
        width=157/max(1,max(d[key]/ref[key] for d in values.values()))
        for k,(a,d) in enumerate(values.items()):
            ratio=d[key]/ref[key]
            y=148+k*39
            color="#58e0b9" if a=="talk" else "#80bcff" if a=="both" else "#b4ced9"
            if j==0:lines.append(f'<text x="27" y="{y}" font-size="15" fill="{color}">{LABEL[a]}</text>')
            lines+=[f'<rect x="{base}" y="{y-12}" width="157" height="12" rx="3" fill="#284554"/>',
                    f'<rect x="{base}" y="{y-12}" width="{ratio*width:.2f}" height="12" rx="3" fill="{color}"/>',
                    f'<text x="{base+220}" y="{y}" font-size="15" text-anchor="end" fill="{color}">{ratio*100:.1f}</text>']
        lines.append(f'<path d="M{base+width:.2f} 123v228" stroke="#fff" stroke-opacity=".6" stroke-dasharray="3 4"/>')
    lines+=['<text x="27" y="385" font-size="14" fill="#b4ced9">Dotted lines mark 100. Columns use different scales. Smaller numbers mean fewer tokens.</text>','</g></svg>']
    save(ROOT/"comparison.svg","\n".join(lines))
if __name__=="__main__":figure(sys.argv[1])
