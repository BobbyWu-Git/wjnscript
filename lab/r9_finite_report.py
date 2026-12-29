"""Check the search artifacts and render exact integer summaries."""
from r9_verify import *
from wjnplan import *
from r9_multiple import events
def run():
    verified=verify(ROOT/'search.csv',14)
    data=json.loads((ROOT/'verification.json').read_bytes())
    assert data==verified
    v=data["totals"]
    multi=json.loads((ROOT/'multiple.json').read_bytes())
    assert len(multi)==84
    model=sum(x["optimum_tokens"] for x in multi)
    assert sum(x["cases"] for x in multi)==v["cases"]
    assert all(r['seven']==r['minimum'] for r in data['rows'])
    lookup={(r["horizon"],r["delay"]):r for r in multi}
    for r in data['rows']:
        x=lookup[r["horizon"],r["delay"]]
        assert x["optimum_tokens"]<=r["minimum"]*(SENDER+CLERK+2)+r["alerts"]*OPERATOR
        assert x["plans"]>=r["plans"]
        trace=events(r["example"],r["horizon"])
        costs=[]
        for cap in [2,7]:
            acts=list(schedule_stream(trace,r["delay"],cap))
            verify_literal_calendar(trace,acts,r["delay"])
            costs.append(sum(k=="review" for _,k,_ in acts))
        assert costs[0]-costs[1]==r['max_gap']
    def row(k,label):
        b=v[k]
        return f'| {label} | {b:,} | {2*b+v["alerts"]:,} | {2*b:,} | {b*46410+v["alerts"]*OPERATOR:,} |'
    table=[f'| {v["cases"]:,} trace and delay combinations | Batches | Wakes incl. operator | Decision tokens | Fixed-price whole tokens |',
           '|---|---:|---:|---:|---:|',row("two","Original, two sheets"),row("seven","Revised, seven sheets"),row("minimum","Exact one-slot minimum"),
           "",f'**{v["plans"]:,}** feasible one-slot dispatch plans are represented. The original rule matched the minimum on **{v["equal"]:,}** cases and used more groups on **{v["worse"]:,}** ({v["worse"]/v["cases"]:.4%}). The seven-sheet rule matched on every case, with zero aggregate gap and zero individual violations. The largest original gap was {max(a["max_gap"] for a in data["rows"])} batches.',
           "",f'All horizons 1–14, all common delays 0–5, zero to two sheets and one independent known fact toggle per tick, with and without a warning. The largest horizon has 28 sheets, 56 hidden binary choices, up to 14 known records and 14 mandatory alerts. We count each trace at each delay separately. The alert column is included in the wake and token totals at {OPERATOR:,} per operator request. These are exact sums of fixed-price simulations, never subscription charges.',
           "","## By time horizon","","| Ticks | Traces × delays | Legal plans | Original above optimum | Extra pairs | Revised above optimum |","|---|---:|---:|---:|---:|---:|"]
    for h in range(1,15):
        bucket=[r for r in data["rows"] if r["horizon"]==h]
        assert len(bucket)==6
        t=lambda k:sum(v[k] for v in bucket)
        table.append(f'| {h} | {t("cases"):,} | {t("plans"):,} | {t("worse"):,} | {t("two")-t("minimum"):,} | {t("improved_gap")} |')
    ticks=json.loads((ROOT/'tick-check.json').read_bytes())
    assert len(ticks)==84 and all(all(x[k]==v for k,v in t.items() if k!="wakes") for x,t in zip(multi,ticks))
    extra=sum(x["plans"] for x in multi)
    table+=["","## Multiple token slots per wake","",
       f'The broader transport allows {extra:,} plans across the same traces. The independently verified wake count is {sum(r["wakes"] for r in ticks):,}. Its exact offline cost is **{model:,}** tokens. Taking every pending sheet at the earliest deadline cost more in {sum(x["eager_gaps"] for x in multi):,} cases. The largest such penalty was {max(x["max_token_gap"] for x in multi)} tokens. The planner selects the least-cost partition by induction over every feasible last group. It needs a public timetable. The streaming rule needs no such foreknowledge.',
       "","## Reproduction","","From the repository root, using Java 17 and Python 3.10 or newer. Use an idle-priority shell for the long search. The Java program prints six sets of CSV rows, one per delay. The delay groups may interleave across runs. Java diagnostics go to standard error. Save standard output as ASCII or UTF-8 without a byte order mark.",
       "","    javac -d . round9/finite/Exact9.java","    java -Xmx96m -cp . Exact9 14 > round9/finite/search.csv","    python r9_verify.py","    python r9_multiple.py","    python r9_tick.py","    python r9_finite_report.py",
       "","With tokenizer dependencies and cached vocabulary files, run python r9_alphabet.py and python r9_symbols.py. The latter checks 21,844 complete round trips across one through seven sheets. The full vocabulary download is unnecessary if the cached files are present.",
       "","[Contract and proof](PROOF.md) · [Java totals](search.csv) · [Independent program](../../r9_verify.py) · [Verified counts](verification.json) · [Multiple slots](multiple.json) · [Try the planner](../USAGE.md)"]
    (ROOT/"RESULTS.md").write_text("\n".join(table)+"\n",encoding="utf8",newline="\n")
    print("\n".join(table[:7]))
if __name__=="__main__":run()
