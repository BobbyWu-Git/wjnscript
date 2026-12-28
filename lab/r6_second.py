"""One amended instruction, applied symmetrically. Run as a separate process."""
import r6_read as reader
import r6_cases as cases
import replay_round6 as replay
import r6_report as report
from pathlib import Path
import sys

ROOT=Path("round6/second")
for mod in [reader,cases,replay,report]:mod.ROOT=ROOT
reader.PROMPT+="""Before replying, check each answer against its supporting records. Recompute the precise result after all amendments. For a decision state the concrete action, the quantities it depends on and any release condition. Distinguish a known prerequisite from an unknown fact. Use the shortest complete reply to each question, without unrelated details.
"""
if __name__=="__main__":
    if "--prepare" in sys.argv:
        for i in range(1,11):cases.prepare(i)
    else:
        replay.main()
