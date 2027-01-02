from r15_delta import *
from r15_prediction import analyze
from r11_summary import blind
import math
def report():
    n=fix('normal');u=fix('ultra');delta()
    d=get(P15/'delta/gate.json')
    a=analyze()
    x=a['union']
    lines=['# Prediction with an actual joint work plan','',
           '| Practice arm | Written | Read | Forecast written | Both incl. forecast | Right | Whole client | Credits equivalent |','|---|---:|---:|---:|---:|---:|---:|---:|']
    for name,v in [('Normal',n),('Ultra',u)]:
        lines.append(f'| {name} | {v["written"][0]} | {v["read"][0]} | 0 | {v["total"][0]} | {v["right"]}/50 | {v["client"]["cli"]:,} | {v["client"]["credits"]:.3f} |')
    lines+=['| Sender corrects assumptions | 1,366 | 1,377 | 1,231 | 3,974 | Not admitted | ≥26,330 | ≥4.961 |','',
            'The public 451-token plan was written first. A different sending desk predicted all 50 messages on that plan. Another author, who never saw those guesses, then wrote what actually happened over ten days building a model railway town. The plan was already known to both parties in every arm and appears in the client prompts. The 1,231-token forecast was private to the sending side. Only corrections would go to the reader. The direct sender used that forecast and all the private observations. Its output alone already determines the proposed reader bill, before paying the reader to act.','',
            'The correction language cost 2,743 on the two message boundaries, saving 20.61% against ultra before the forecast. Charging the forecast output makes it 15.02% more than ultra. Sending the forecast to the reader too would cost another 1,231. Forecast output alone is charged here, since the subscription cloud line returned no usable client totals. The sender CLI had a further 10 reasoning tokens included in the actual 26,330. The comparison is incomplete and the unqualified candidate was screened out before a reader call. The plan and the 50-token interpretation instruction would also count in any reader call. No break-even against ultra when each run requires new predictions.','',
            '## Intake defect and frozen scoring','',
            'The observation author numbered every record with a number and space, without punctuation. Our generic parser kept those numbers. Both sends and readings dropped the labels, causing the original numerical check to fail all 50 in each arm. The retained first score is 0/50 for both. A strict sequential-label check removed just those 50 prefixes from the keys. No writer, reader, rubric or scoring code changed. Both original records and rescored archives are included. The ordering can be verified against the independent assignment and original author output. Some messages have numbers only in words. Never use this conversation as a sealed sample.','',
            '## Where could the savings come from?','',
            'With 1,231 already written and an 11-token notice, the 30% gate leaves 1,176 tokens to divide across writing and reading 50 corrections. That allows approximately 11.76 tokens per message on each side. For half of ultra that drops to 4.85. This arithmetic holds for two equal message boundaries plus that notice. It assumes zero framing cost. A recipient who must read the forecast as well exceeds the 30% gate before a single correction. After-the-fact transformation of a full ultra send leaves 1,722 already spent.','',
            '| Counter | Normal | Ultra | Delta only | Delta + prediction |','|---|---:|---:|---:|---:|']
    for i,k in enumerate(NAMES):lines.append(f'| {k} | {n["total"][i]} | {u["total"][i]} | {d["total"][i]} | {d["plus_forecast"][i]} |')
    lines+=['','## Assumptions tested by clause','',
            'Of 157 clauses, several shared the topic without sharing the action or outcome. Each rule omits only eligible clauses, protecting literal numbers and code. Rank on worst-counter ratio plus twice the fraction of turns losing content stems absent from all candidate evidence. The six leading crosses are followed by a deliberately reckless union. This is a screening proxy only. The union omits 38 clauses. In 37, at least one content stem is absent even from the plan, the forecast and the preceding message together. It still only saves 24.54% before prediction. Zero removals win the penalty-weighted ranking. The candidate prices below optimistically give the receiver direct understanding and the sender free prediction.','',
            '| Predictor | Omitted | Omitted with new stems | Native sender | Native reader | Total |','|---|---:|---:|---:|---:|---:|']
    for v in a['single']+a['mixes']+[dict(x,name='Union')]:
        lines.append(f'| {v["name"]} | {v["removed"]} | {v["orphans"]} | {v["w"][0]} | {v["r"][0]} | {v["total"][0]} |')
    lines+=['','## Distance by speech act','','Written and intended read costs include prediction by line. Conditional floor varies ordinary decimal digits only and preserves notices. No action score for the proposed delta.','',
            '| Kind | Normal | Ultra | Delta incl. prediction | Floor | Gap | Normal right | Ultra right |','|---|---:|---:|---:|---:|---:|---:|']
    j=unframe(job());ms=j['messages']
    def splitcost(path):return [v[0] for v in item_cost(get(P15/path/'sender.json')['answer'][-1],50)]
    def col(path):
        log=get(P15/path/'unframed/archive.json')['records']
        return [x+y[0] for x,y in zip(splitcost(path),item_cost('\n'.join(z['wire'] for z in log),50))],[z['right'] for z in log]
    A,na=col('normal');B,ub=col('ultra')
    C=splitcost('delta')
    pr=get(P15/'design/forecast.json')['answer']
    wr='\n'.join((v+" "+literal(m)).rstrip() for v,m in zip(parse(get(P15/'delta/sender.json')['answer'][-1],50),ms))
    C=[x+y[0]+z[0] for x,y,z in zip(C,item_cost(wr,50),item_cost(pr,50))]
    low=[ct(literal(m))[0]+2*sum(c.isdecimal() for c in body(m))*math.log(10,55622) for m in ms]
    assert (sum(A),sum(B),sum(C))==(4325,3455,3974)
    for k in TYPES+["All"]:
        idx=[i for i,m in enumerate(ms) if k=="All" or m["kind"]==k]
        def avg(v):return sum(v[i] for i in idx)/len(idx)
        lines.append(f'| {k} | {avg(A):.2f} | {avg(B):.2f} | {avg(C):.2f} | {avg(low):.2f} | {avg(C)-avg(low):.2f} | {sum(na[i] for i in idx)}/{len(idx)} | {sum(ub[i] for i in idx)}/{len(idx)} |')
    lines+=['','[Initial agreement](design/agreement.json) · [Blind forecast](design/forecast.json) · [Later observations](design/observations.json) · [Practice corrections](delta/sender.json) · [Scores](predictors.json)']
    save(P15/'RESULTS.md','\n'.join(lines))
    print(lines[-3])
    return a
if __name__=='__main__':report()
