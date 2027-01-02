"""Fixed synthetic notebooks, independent of the vocabulary costs. All arms get the identical private facts."""
from r31_plan import ct,NAMES,TYPES,intro,Path,get,write,save,sha
import re,sys
D32=Path("round14")
LENGTHS=(2,10,50)
RECORDS=[
"""Curling replay desk. I review scoring stones, you enter the end. Compare the overhead and side images, then post the count. The center pin is our reference. Distances in millimeters. Only the official can settle a tie.
1A red stone, 2B yellow stone, 3H overhead image, 4S side image, 5P center pin, 6C scorecard, 7E current end, 8J official, 9F final count. Open: decide nearest stone and record this end.""",
"""Sugar showpiece studio. I assemble the flowers, you arrange the window. We agreed to fit the small spray, check the light, then mount the large spray. We noted the base height yesterday. Dimensions in mm.
1A small spray, 2B large spray, 3C center flower, 4D glass dome, 5L lamp, 6M mirror base, 7P back panel, 8T turntable, 9W display window. Keep the front edge clear. Open: fit, rotation and window placement.""",
"""Model yacht regatta. I run timing, you maintain the results board. Match log times to the finish camera before posting each heat. Boats use two laps. Course goes from the starting line around both marks and back through the line. The judge confirms any disputed finish. Times in seconds unless marked otherwise.
1A Acorn, 2B Breeze, 3C Comet, 4G starting line, 5N north mark, 6W west mark, 7F finish camera, 8L timing log, 9R results board. Reference clock checked before racing. Open: test the timing program, run heats, reconcile totals."""
]
NOTES=[
"""9 red from pin 147 mm overhead; yellow 149 mm overhead
3 question to receiver; same order visible in side image?""",
"""0 receiver place black velvet strip behind small spray; sender prepare large spray
1 small spray mounted; center flower 6 mm below dome
2 velvet strip visible in mirror base only during rotation
4 sender confirmation; lamp reflection absent when velvet strip folded inward
5 turntable stopped after half a revolution; velvet strip caught below rim | Do not restart until I clear the rim.
6 sender proposes shortening velvet strip by 12 mm; receiver to assess first
7 actual clearance above center flower 4 mm instead of 6; base shim omitted in first reading
8 sender against raising dome; prefers flatter sugar leaves
10 turntable timer changed to §pause_ms = 800§ between rotations
11 shorter velvet fitted; two clean rotations; large spray still on bench | Window placement is not approved yet.""",
"""0 receiver clear yesterday's practice times from results board; sender retain timing log
1 timing log archived; finish camera synchronized to reference clock
2 image counter resets each time sender switches from preview to recording
3 question whether receiver saw same reset during yesterday's practice
4 sender confirmation; reset affects frame numbers only, recorded time continuous
10 sender changed program to §lap_count = 2§ for all boats
6 sender to wave silver pennant at start; receiver record time of wave
9 trial heat; Acorn 86.4, Breeze 88.1, Comet 87.6
5 Breeze first crossing missing from timing log despite visible bow on camera
7 correction; missing crossing belonged to Comet, not Breeze
8 sender rejects rerunning whole trial; proposes checking finish camera against timing log first
11 Acorn and Breeze confirmed by replay; Comet still under review | Do not post the trial times.
0 receiver bring yellow tally card to starting line before first scored heat
1 silver pennant waved by sender; all three boats started
2 Breeze passed inside north mark on first lap
3 question to receiver; any view of gap between Breeze and north mark?
4 sender answer; second angle shows clear water between hull and mark | I am unsure which side the bow passed.
6 sender proposes moving north mark outward one meter for next heat
8 sender against moving west mark too; would change both legs
9 first heat; Acorn 84.2, Breeze 82.9, Comet 86.3
5 finish camera skipped final 2 seconds of Comet run | Keep Comet off the results board until the judge checks the log.
7 Acorn corrected from 84.2 to 84.7; initial figure rounded down in error
10 timing display changed to §precision = 1§; underlying times untouched
11 first heat; judge accepted Comet time from timing log; Breeze passage unresolved
0 receiver copy Acorn and Comet times onto yellow tally card; leave Breeze line blank
1 sender waved silver pennant for second heat; north mark still in original position
2 Breeze again passed inside north mark on first lap
4 judge confirms this time Breeze returned and rounded mark correctly
3 question whether receiver recorded the extra turn on yellow tally card
9 second heat; Acorn 80.5, Breeze 89.8, Comet 81.3
5 timing log lists Comet twice; duplicate carries identical timestamp
10 sender changed filter to §key = boat_id, timestamp§
7 sender correction; duplicate came from manual entry, not filter
6 sender to compare finish camera and timing log before deleting any duplicate | Do not remove either entry yet.
8 sender disputes awarding Acorn fastest overall before final heat
11 comparison complete; only one Comet finish visible; judge kept automatic entry
0 receiver reset yellow tally card for final heat; preserve first two sheets
1 sender waved silver pennant for final heat; all three crossed starting line together
2 Breeze passed inside north mark on first lap again; judge raised white flag
3 question to receiver; was white flag raised before or after Breeze turned back?
4 sender answer; replay shows flag first, then Breeze returned around mark
5 finish camera lost focus as Acorn crossed | The exact finish order is uncertain.
9 final heat raw times; Acorn 79.6, Breeze 89.5, Comet 79.7
6 sender proposes joint first place if judge cannot separate Acorn and Comet
7 correction; Comet time 79.5, not 79.7; read wrong row
10 sender changed standings to §sort = total_time§ instead of best single heat
8 sender opposes including trial heat in total
11 judge confirmed Breeze rounded north mark correctly in first heat; three scored heats now count
2 sender found 0.1 second difference between posted and logged Acorn total
6 receiver to compare yellow tally card with timing log; sender to recalculate Acorn total | Wait for my confirmation before posting final standings."""
]
def notes():
    rows=[]
    for i,txt in enumerate(NOTES):
        assert len(txt.splitlines())==LENGTHS[i]
        for j,l in enumerate(txt.replace('§',chr(96)).splitlines(),1):
            k,content=l.split(' ',1);x,_,y=content.partition(' | ')
            rows.append(dict(case=i,turn=j,kind=TYPES[int(k)],facts=x,notice=y))
    assert len(rows)==62 and len({r['kind'] for r in rows})==12
    return rows
if __name__=='__main__':
    write(D32/'inputs.json',notes())
    save(D32/'records.txt','\n\n'.join(RECORDS))
    print(len(notes()),sum(bool(m['notice']) for m in notes()),sha((D32/'inputs.json').read_bytes()))
