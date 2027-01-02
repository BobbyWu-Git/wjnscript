"""Normalize independent observations into private, unrendered fact notes, identical in all arms.
Source files remain unchanged. No wire form or compressed part codes in the notes.
"""
from r31_plan import *
NOTES="""amber competitor time; left slip 12.84 seconds; right slip 12.48 seconds
question to receiver; amber competitor time they entered on scoreboard
assignment; receiver fit temporary mounting hook to display stand; sender weigh arms
left arm 186 grams; right arm 202 grams with glass pendant attached
brass disc catching on raised screw beneath center joint
flat screw head sufficient clearance; disc to joint gap 4 mm
spin test halted halfway; temporary mounting hook twisted loose
plan; receiver replace hook with locking hook; sender reposition counterweight
correction; right arm 198 grams; spare screw left in weighing tray
sender favors retaining counterweight at 65 mm despite receiver suggestion to move inward
spin test motor setting changed; speed = 3 revolutions per minute
since hook replacement two complete rotations; both arms level throughout; ready for receiver installation decision
Alpine lot arrival two envelopes; question whether exchange desk received a third
request to receiver; search incoming basket for another envelope with Alpine lot seal
scanner halt midway through first Alpine envelope
sender plan; finish Alpine count by hand then clean scanner rollers
packing slip evidence; both Alpine envelopes accounted for
sender Alpine count 32 against desk estimate 30
first envelope 18; second 14; both counted before scanning resumed
scanner setting change after roller cleaning; §feed_speed = 2§
two Alpine stamps matching earlier entries in both catalogue number and watermark
corrected Alpine originals 30; two copies relocated to duplicate tray
Bridge lot; three envelopes; counts 9, 11 and 7 respectively
first two Bridge envelopes checked against printed catalogue
sender disputes catalogue match for blue suspension bridge stamp
blue suspension bridge stamp; arrived in second envelope; scanned twice
two scans of same physical stamp; now in separate sleeve
scanner missed edge perforations of sleeved stamp
question whether exchange desk has perforation gauge
scanner setting change for remaining loose stamps; §edge_crop = 0§
Bridge preliminary count; 23 originals, three duplicates, one disputed
correction; third Bridge envelope actually eight; one stamp stuck inside flap
receiver to bring perforation gauge and disputed sleeve to curator
extra Bridge stamp checked; entered as original
Coastal lot; folded sheet in largest envelope
sender plan; count exposed rows first and examine fold under magnification
all four Coastal envelopes counted; folded sheet still in envelope
sender plan; check concealed row using catalogue sheet diagram
receiver to set shallow support board beside Coastal tray
concealed row correction six to five after marginal strip check
sorting rule changed for loose stamps; §duplicate = catalogue_match and watermark_match§
Coastal count completed by hand; then loose stamps scanned with cropping disabled
sorting rule grouped two different Coastal colour varieties as duplicates
printed catalogue distinguishes two varieties by lighthouse roof colour
sender disagrees with classifying green roof variety as duplicate
request to receiver; bring daylight lamp to Coastal tray
under lamp; Coastal 36 total, 32 originals, four duplicates
printed catalogue; both roof colours under separate variety headings
sorting rule updated; §duplicate = catalogue_match and watermark_match and colour_match§
sender plan; rerun loose Coastal stamps and reconcile all three ledger entries
Bridge ledger subtotal correction 27 to 28 including disputed stamp
curator identification; blue suspension bridge stamp listed perforation variety
question whether curator signed release beside Bridge ledger entry
curator signed release received; blue suspension bridge stamp returned to Bridge tray
label printer advanced two blank labels then stopped
receiver to switch off label printer and clear backing strip
spare label roll fits spindle; first test label printed cleanly
sender opposes inclusion of nine duplicates in display total
ledger reconciled; 96 received, nine duplicates, 87 originals for display
all three lot labels printed after reconciliation; Bridge label includes released variety
Coastal label covering folded sheet's marginal strip in display tray
sender plan; reposition Coastal label""".replace('§',chr(96)).splitlines()
def prepare():
    data=get(D31/'facts.json')
    assert len(NOTES)==len(data)==62
    for m,atom in zip(data,NOTES):m['facts']=atom
    assert not data[-1]['notice']
    data[-1]['notice']='You can display all three lots after I reposition the Coastal label.'
    write(D31/'inputs.json',data)
    print(len(data),sum(bool(m['notice']) for m in data))
if __name__=='__main__':prepare()
