"""Compact, comparable scales. Never substitute the secondary replay for the experiment."""
from r9_report import *
def chart(stage="new",target="round9/comparison.svg"):
    data=get(D/stage/"counts.json")["total"]
    n=20 if stage=="new" else 12
    order=["normal","brief","ultra","bundle","wake","single","manual"]
    names=["Normal","Be brief","Caveman ultra","WJNscript 9","Wake to verify","Send separately","Manual reports"]
    w,h=1080,676
    pieces=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="title"><title id="title">Whole job tokens and accuracy, {n} synthetic jobs</title>']
    def rect(x,y,l,h,color,r=0):
        pieces.append(f'<rect x="{x}" y="{y}" width="{l}" height="{h}" fill="{color}" rx="{r}"/>')
    def label(x,y,s,sz=20,col="#142f45",bold=False,right=False):
        pieces.append(f'<text x="{x}" y="{y}" font-family="Helvetica,Arial,sans-serif" font-size="{sz}" font-weight="{700 if bold else 400}" fill="{col}" text-anchor="{"end" if right else "start"}">{s}</text>')
    rect(0,0,w,h,"#f6f8fb",12)
    label(36,43,"WJNscript    /    ROUND 9",16,"#455d78",True)
    label(36,93,"Cost per job and correct outcomes",36,bold=True)
    label(36,130,f"Codex Sol    /    {n} invented jobs    /    All input and output, including cache hits",20,"#425269")
    for x,l in [(36,"METHOD"),(278,"CLIENT TOKENS"),(782,"CREDITS"),(904,"WAKES"),(1040,"RIGHT")]:
        label(x,180,l,15,"#425269",True,x>500)
    maximum=max(r["cli"] for r in data.values())
    for i,(k,l) in enumerate(zip(order,names)):
        v=data[k]
        y=218+53*i+25*(i>3)
        if i==3:rect(22,y-32,1036,49,"#e1e9fc",8)
        if i==4:label(36,y-42,"REMOVING ONE FEATURE",14,"#445d7b",True)
        label(36,y,l,21,bold=i==3)
        rect(278,y-18,278,18,"#dfe5ec",3)
        rect(278,y-18,round(278*v["cli"]/maximum,1),18,"#284fbc" if i==3 else "#748ba3",3)
        for x,num in [(661,f'{v["cli"]/n:,.0f}'),(782,f'{v["credits"]/n:.3f}'),(904,f'{v["wakes"]/n:.2f}'),(1040,f'{v["done"]}/{n}')]:
            label(x,y,num,20,bold=i==3,right=True)
    rect(35,594,1009,1,"#cfdae7")
    label(36,627,"Credits are estimates from the observed cache split. Each request counts as a wake.",18,"#425269")
    label(36,655,"A job fails on a wrong register, decision, bin assignment or mandatory hold.",18,"#425269")
    save(target,"\n".join(pieces+["</svg>"]))
if __name__=="__main__":chart()
