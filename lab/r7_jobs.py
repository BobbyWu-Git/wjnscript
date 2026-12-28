"""Small synthetic projects. Every file is generated locally. No model text is executed."""
import random,re,json
from pathlib import Path
from wjnread import view
D=Path("round7")
KINDS=["lead","chain","review","solo","human"]
NOUNS="tile parcel lantern stencil gear envelope button handle banner cushion drum sample puzzle lens spool shade label buckle tray panel stamp decal rail poster screen reel frame roll badge latch cord sail tag block print".split()
def job(seed,k):
    rng=random.Random(seed+k*937)
    kind=KINDS[k%5]
    noun=NOUNS[(k+seed)%len(NOUNS)]
    data=dict(kind=kind,noun=noun,files={})
    def table(name,heading,body):
        # Plain source used in both the complete-file and exact-range arms.
        chunks=[]
        for j in range(7):
            rows=[f"[batch {j+1}]",heading]
            if j==3:rows+=body
            else:rows += [f"ref{j}{n:02},{rng.randint(10,96)},{rng.randint(1,8)}" for n in range(14)]
            chunks.append(rows)
        start=1+sum(len(x) for x in chunks[:3])
        data["files"][name]=["\n".join(l for x in chunks for l in x)+"\n",start,start+len(chunks[3])-1]
    if kind=="lead":
        goal=rng.randint(70,112)
        values=[rng.randint(26,65),rng.randint(25,64)]
        data.update(goal=goal,counts=values,expect=[v if rng.random()<.52 else v+rng.choice([-4,3,6]) for v in values])
        for part,v in zip(["east","west"],values):
            lost=rng.randint(1,9)
            table(part+".csv","region,gross,damaged",[f"{part},{v+lost},{lost}"])
        data["answer"]=max(0,goal-sum(values))
    if kind=="chain":
        names="Alder Birch Crane Dawn Elm Flint Gate Hazel Ivory Jade Kite Loft Mint Nook Oak Pine Quartz Ridge Sand Thyme Umber Vale Wave Yew Zinc".split()
        rng.shuffle(names)
        route=names[:5]
        data.update(route=route,expect=[])
        for j in range(4):
            body=[f"{route[j]},{route[j+1]},active"]
            for t in range(4):body.append(f"{names[6+4*j+t]},{rng.choice(names)},active")
            rng.shuffle(body)
            table(f"map{j+1}.csv","from,to,status",body)
            data["expect"].append(route[j+1] if rng.random()<.5 else names[-j-1])
        data["answer"]=route[-1]
    if kind=="review":
        capacity=rng.randint(36,95)
        reserve=rng.randint(2,9)
        change=rng.choice([0,3,5,7])
        data.update(capacity=capacity,reserve=reserve,change=change,answer=capacity-reserve-change)
        table("limits.csv","line,capacity,base_reserve",[f"{noun},{capacity},{reserve}"])
        table("rulings.csv","line,extra_reserve,revision",[f"{noun},{change},2"])
    if kind=="solo":
        rows=[rng.randint(3,18) for _ in range(8)]
        target=rng.randrange(100,900)
        loss=rng.randint(3,9)
        data.update(rows=rows,target=target,loss=loss,answer=sum(rows)-loss)
        table("batches.csv","item,lot,missing",[f"{noun},{target},{loss}"])
    if kind=="human":
        gross=rng.randint(32,84)
        reserved=rng.randint(4,15)
        data.update(answer=gross-reserved,gross=gross,reserve=reserved)
        table("availability.csv","item,total,reserved",[f"{noun},{gross},{reserved}"])
    return data

def tool(j,cmd):
    if cmd.strip()!=f"sum {j['target']}":return "Unknown lot or operation."
    return "counted units: "+str(sum(j["rows"]))

def check_config(text,key,expected):
    return bool(re.fullmatch(re.escape(key)+r"\s*=\s*"+re.escape(str(expected)),text.strip()))
