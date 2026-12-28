// Independent semantic reader for canonical input. Validation is Python's check command.
import { readFileSync } from "node:fs";

export function read(text) {
  if (text.startsWith("@ ")) {
    const [header,...lines] = text.split("\n");
    const dict = header.slice(2).split(" ");
    const lookup = letter => dict[letter.charCodeAt(0)-97];
    const tags = {G:"goal",F:"facts",L:"limits",S:"state",R:"results",
                  E:"evidence",Q:"questions",A:"request"};
    const out = Object.fromEntries(Object.values(tags).map(key=>[key,[]]));
    for (const line of lines) {
      const [tag,...pairs] = line.split(" ");
      for (let i=0;i<pairs.length;i+=2) {
        const word = pairs[i+1];
        const cut = word.indexOf("=")+1;
        const val = word.slice(cut);
        out[tags[tag]].push([lookup(pairs[i]),lookup(word[0]),word.slice(1,cut),
                            Number.isNaN(Number(val)) ? lookup(val) : Number(val)]);
      }
    }
    return out;
  }
  const [g,x,location,limit,progress,proof,issue,next] = text.split(" ");
  const head = s => s.replace(/[0-9]+$/,"");
  const count = s => Number(s.slice(head(s).length));
  const eq = (p,v) => [[x,p,"=",v]];
  return {
    goal:eq(g,head(location)), facts:eq("target",count(location)),
    limits:[[x,head(limit),"<=",count(limit)]], state:eq("state",head(progress)),
    results:eq("done",count(progress)), evidence:eq("source",proof),
    questions:eq("open",issue), request:eq("action",next)
  };
}

console.log(JSON.stringify(JSON.parse(readFileSync(0,"utf8")).map(read)));
