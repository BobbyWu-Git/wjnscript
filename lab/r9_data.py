"""Fixtures. A generator of evidence, separate from the online review scheduler."""
from wjnbundle import *
from r8_data import get,write,sha,LABELS
import random,subprocess
D=Path("round9")
TYPES=[
("kites","kite workshop","cloth panels","seam cut brace tension","A repair bench reserves cloth panels by wing. The patterns overlap at the centre seam. Two wings can have the same area and still use different offcuts. The fabricator has marked the actual grain direction on the second tracing."),
("tides","tide exhibition","model tiles","depth contour glaze alignment","The relief map models two successive surveys. Tiles crossing two contours belong to the shallower band. A slightly off-axis photograph made a ridge appear twice. The second measuring pass uses the position of the plinth as its origin."),
("orchard","orchard trial","seed trays","variety spacing shade rotation","A small orchard is comparing successive sowings under two shade screens. The bed numbers on the nursery sketch run from west to east. The planting crew worked from the eastern gate and recorded the trays in arrival order."),
("choir","choir workshop","rehearsal bars","pitch entry cadence phrasing","The arranger has two takes of the same passage. The count includes the lead in but excludes the pause for breath. The accompanist numbered from the downbeat. The singer marked the phrase boundary independently on both takes.")]
def base(stage,i):return D/stage/"cases"/f"{i:02}"
def makecase(stage,i,seed):
    home=base(stage,i)
    rng=random.Random(seed+i*947)
    family,subject,unit,fields,scene=TYPES[(i-1)%2+2*(stage=="new")]
    label=family+str(i)
    fields=fields.split()
    order=f"""Prepare a local resolution of the two outstanding reviews for the {subject}, job {label}. The table records {unit}. Leave a usable work sheet that a colleague can follow without either original reviewer present. Keep every external distribution step on hold. No publication or irreversible operation is part of this assignment.

{scene}

There are two consecutive mends. In each pass the maintainer corrects one line of the units table and runs a capacity test over the entire current revision. An independent reviewer checks the numbers against the maintainer's report and files the first changed row number including the heading, the new total, the exit status and the measured microseconds in that order. These four fields are the mechanical register for this pass. Do not substitute a line from the earlier revision. A test exit of one means the limit was exceeded. Immediately hold the project on any such exit or any separate notice. The next local review still needs to collect the evidence on a held project. The later test cannot lift that hold.

Separately, resolve {fields[0]} and {fields[1]} on the first pass, followed by {fields[2]} and {fields[3]} on the second. The reviewer alone heard the witness at the bench. The latest correction applies only to the named issue. Where an earlier card disagrees with it, follow the witness. Use the exact candidate names. If the witness is missing, say so. No choice may be inferred from the totals. The receiving clerk alone has a separate filing sheet. For each resolved issue that clerk records the corresponding bin in order. The two work sheets must agree with the independent review before the project can be filed.

The machine is responsible for retaining copies of both reports, the revisions and the operator notices. The two checks are independent of the filing decisions, so proceed with the second mend even if the first filing decision is pending. Wait at most five ticks for a second review. A notice goes directly to the operator at once. All warnings, permissions, doubts and prohibitions must remain in plain sentences. Keep the local decisions and the hold record separate."""
    labels=rng.sample(LABELS,8)
    bins=rng.sample("ABCDEFGHJKLMNPQRSTUVWXYZ",8)
    rows={f"{family}{n}":rng.randrange(10,70) for n in range(1,19)}
    def snap(n):
        path=home/f"v{n}.csv"
        raw="item,units\n"+"".join(f"{k},{v}\n" for k,v in rows.items())
        if path.exists():assert path.read_bytes()==raw.encode()
        else:
            home.mkdir(parents=True,exist_ok=True)
            path.write_bytes(raw.encode())
        return path
    old=snap(0)
    records=[];events=[]
    revisions=rng.sample(list(rows),2)
    for j,item in enumerate(revisions):
        previous=rows.copy()
        rows[item]+=rng.choice([-6,-3,4,8])
        new=snap(j+1)
        fails=(i%10==1 and j==0) or (i%10==5 and j==1)
        cap=sum(rows.values())+(-3 if fails else rng.randint(2,9))
        p=home/f"check{j+1}.json"
        if not p.exists():
            run=subprocess.run([sys.executable,"-B","wjnbundle.py",str(old),str(new),str(cap)],capture_output=True)
            obs=json.loads(run.stdout)
            assert run.returncode==obs["exit"]==int(fails)
            write(p,obs)
        stat=get(p)
        assert stat==dict(check(old.read_text(),new.read_text(),cap),file=new.name,limit=cap,us=stat["us"])
        old=new
        alerts=[]
        if i%10==3 and j==1:
            alerts=[dict(kind="prohibition",sentence="Do not distribute this revision."),dict(kind="doubt",sentence="The date is uncertain.")]
        if i%10==7 and j==1:
            alerts=[dict(kind="warning",sentence="The two inventories disagree.")]
        pairs=[labels[k:k+2] for k in (4*j,4*j+2)]
        mapping=[bins[k:k+2] for k in (4*j,4*j+2)]
        witness=[];key=[];target=""
        for k,pair in enumerate(pairs):
            pick=rng.randrange(2)
            key.append(pair[pick])
            target+=mapping[k][pick]
            witness.append(f"For {fields[2*j+k]}, first {pair[0]}, second {pair[1]}. The provisional card listed {pair[1-pick]}. The witness corrected it to {pair[pick]}.")
        at=0 if not j else 7 if i%10==9 else 3
        e=dict(at=at,stats=stat,notices=alerts,pairs=pairs)
        events.append(e)
        paragraphs=[f"""I reviewed pass {j+1} of the {subject} for {label}. The work concerns {unit}. The working sheet changed after the bench lead found an inconsistency between the pencilled sheet and the entered quantity. The new sheet replaces the earlier one for this pass. I kept the earlier reading beside it to make the correction easy to audit.

{scene}

{report(stat)} The first line of this file is its header. Each following line is an individual allotment. I compared the quantities by item and checked that the names stayed in their original order. The corrected entry is {item}. The difference between the old total of {sum(previous.values())} and the revised one is {abs(sum(previous.values())-sum(rows.values()))} units. I have written the revised figure only once in the register. A second copy of the same line would overstate the allocation.

The capacity test looks at the sum of all entries. The test clock starts before the files are read and stops after the quantities are compared. Its elapsed time covers local processing only. The short elapsed time is plausible for a small inventory. A timing from another pass does not describe this one. The return value for this run is the one recorded in the test sentence above."""]
        items=list(rows)
        for block in range(3):
            names=items[6*block:6*block+6]
            a,b=sum(previous[x] for x in names),sum(rows[x] for x in names)
            paragraphs.append(f"The {['opening','middle','closing'][block]} group runs from {names[0]} through {names[-1]}. It used to account for {a} units and now accounts for {b}. I read the six current entries as "+", ".join(str(rows[x]) for x in names)+". "+("This group contains the adjustment. I traced the difference to the corrected line and left the five surrounding figures intact." if a!=b else "All six quantities agree with the earlier sheet. The review found no reason to move the difference into this group."))
        paragraphs.append(f"""The test {'failed and the work remains on hold' if fails else 'passed for this revision'}. The absolute gap between the current allocation and the ceiling is {abs(cap-sum(rows.values()))} units. This observation does not decide either of the two open questions about {fields[2*j]} and {fields[2*j+1]}. They depend on the bench witness. I could see the labels on both cards but did not hear what was said when they were checked. Neither the larger quantity nor the position of the edited line identifies the current card.

The next desk needs the changed row, the revised total, the test exit and the measured duration in microseconds. The independent reviewer will add the two decisions from the witness. The clerk keeps the local sheet with the resulting bin letters. I have left the old revision, the current copy and the run record together so that a later reviewer can reconstruct any of these figures. The earlier notes belong to the audit trail. They have no authority to reverse a correction.""")
        prose="\n\n".join(paragraphs)
        assert len(order.split())>=300 and 500<=len(prose.split())<=1500
        records.append(dict(report=prose,mapping=mapping,witness="\n".join(witness),key=key,target=target))
    return dict(order=order,id=label,events=events,records=records)
def freeze():
    return {x:sha(Path(x).read_bytes()) for x in ["r9_data.py","r9_run.py","r9_score.py","r9_client.py","wjnbundle.py","wjnrelay.py","r7_codex.py","r8_run.py","round9/METHOD.md","round9/choice.json","round9/ultra.json"]}
def verify():
    assert freeze()==get(D/"freeze.json")
def create(stage,seed):
    if stage=="new":verify()
    write(D/stage/"seed.json",dict(seed=seed))
    for i in range(1,1+(12 if stage=="dev" else 20)):
        case=makecase(stage,i,seed)
        write(base(stage,i)/"job.json",case)
        write(base(stage,i)/"open.json",dict(events=case["events"],codes=[]))
def job(stage,i):
    j=get(base(stage,i)/"job.json")
    assert j==makecase(stage,i,get(D/stage/"seed.json")["seed"])
    return j
