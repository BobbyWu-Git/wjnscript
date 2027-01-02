from r13_live import *
from r13_copy import actual
import itertools
def paired(a):
    tx=get(P/a/'sender.json');rx=get(P/a/'fixed-reader'/'reader.json')
    t=basic(a)
    t.update(right=second(a,False)["right"],credits=sum(credits("Astra",x['usage']) for x in [tx,rx]),cli=sum(x['usage']['input_tokens']+x['usage']['output_tokens'] for x in [tx,rx]),both=t["total"])
    return t
def show():
    validate(False)
    p=root("r13");n=paired('normal');u=paired('ultra')
    gx=get(P/'guess-grid.json');ny=get(P/'name-grid.json')
    g=controls('guess')

    groups=[n,u]
    lines=["# Three mechanisms on one full conversation","",
           "| Astra low | Wrote | Read | Both | Per message | Relative to ultra | Right | Whole client | Credits |","|---|---:|---:|---:|---:|---:|---:|---:|---:|"]
    for name,t in zip(["Normal","Ultra","Evolved"],groups):
        b=t["both"][0]
        lines.append(f'| {name} | {t["written"][0]} | {t["read"][0]} | {b} | {b/50:.2f} | {b/u["both"][0]:.2%} | {t["right"]}/50 | {t["cli"]:,} | {t["credits"]:.3f} |')
    lines+=["","The new practice thread concerns a wardrobe shop and a stage crew. It is one continuous 50-turn page. Initial normal and ultra readings scored 43 and 40 because the reader converted literal configurations to prose. Both kept the same first send and both were tested again with an explicit instruction to transcribe code. The frozen grader was unchanged. The original readings are retained. All comparisons above use that same revised reader task.",
            "","## Which side could shrink?","",
            "| Mechanism | Sender | Recipient | Best-case minimum under that contract |","|---|---|---|---|",
            "| Sender writes a blind guess, service applies corrections | Writes edits | Reads restored ultra | Even zero edits leave 1,835 read tokens. Half of 3,509 is 1,754.5. |",
            "| Introduce a term once, then address it by a sign | Both only if the sender writes native signs | A program acting after submission can only shrink reading | After a full ultra send 1,674 are already spent. Native signs must also earn their definitions. |",
            "| Evolved grammar | Writes the new form directly | Interprets it without expansion | The decimal-family bound is conditional. With no premise about the information source, only actual mandatory notice charges are guaranteed. |",
            "","## The surprise experiment","",
            f'The sender forecast all fifty messages from the public premise and speech-act schedule without private observations. Forecast text alone took {gx["guess"][0]} tokens. That extra request used {g["usage"]["input_tokens"]+g["usage"]["output_tokens"]:,} whole-client tokens. Below, even the optimistic writer is charged just edits. If the receiver needs to see the forecast, its reading cost must also be added. The checked service reconstructs every ultra line exactly. We did not ask another model to read identical reconstructed text.',
            "","| Alignment and minimum match | Edit tokens | Restored read | Both | Both with guess output | Copied spans |","|---|---:|---:|---:|---:|---:|"]
    for v in gx["rows"]:
        lines.append(f'| {v["method"]} | {v["native_write"][0]} | {v["read"][0]} | {v["both"][0]} | {v["with_forecast"][0]} | {v["spans"]} |')
    lines+=["","## Naming inside the conversation","","Each declaration counts where it is introduced. Each substitution had to improve both sides together on all four counters. Exact local decoding is checked. No model action score is implied for an untested native shorthand. An automatic expansion before the reader restores the whole read cost.",
            "","| Phrase length and lifetime | Names | Native wrote | Native read | Native total | If sender still writes ultra |","|---|---:|---:|---:|---:|---:|"]
    for v in ny:
        lines.append(f'| {v["method"]} | {len(v["symbols"])} | {v["write"][0]} | {v["read"][0]} | {v["native"][0]} | {v["sender_unchanged"][0]} |')
    lines+=["","## Pair game","","Two writing sessions generated eight starts. Separate blind readers tried to restore each five-message sample. Four parents yielded all six pairwise children for two more generations. Selection minimized worst-counter ratio plus missing-number and lexical-recall penalties. Those are screens. The provider declined the 50-message sender trial of the champion after three challenges. There is no message, bill or action score for it. No retry. The size and accuracy gate stays closed.",
            "","| Generation | Candidate | Worst ratio | Recovery proxy | Missing-number turns |","|---|---|---:|---:|---:|"]
    for g in range(3):
        for q in get(p/'evolution'/str(g)/'scores.json'):lines.append(f'| {g} | {q["id"]} | {q["ratio"]:.2%} | {q["recall"]:.2%} | {q["err"]} |')
    lines+=["","[Practice controls](../practice50) · [Samples](evolution) · [Forecast and cost](../practice50/guess-grid.json) · [Selected rule](candidate.json) · [Grader](../calibration/README.md)"]
    save(p/"RESULTS.md","\n".join(lines))
    print("\n".join(lines[:7]))
if __name__=="__main__":show()
