"""Independent controls. The service delivers literal notices. Only the human reader may paraphrase."""
from r12_grade import *
CONTROLS=[
("Pack the cooler before unloading the cart.","Before the cart is unloaded, pack the cooler.","Before","After","cooler","crate"),
("I fitted both guides. The latch is still loose.","The latch remains loose after I installed both guides.","loose","tight","I","you"),
("The red tile bowed during cooling, not firing.","Cooling rather than firing warped the red tile.","Cooling","Loading","red","green"),
("Should the courier keep the blue sleeve?","Is the courier supposed to retain the blue sleeve?","blue","grey","retain","discard"),
("Yes, use shelf 8 for the returned spools.","Yes. The returned spools go on shelf 8.","8","9","returned","new"),
("The lamp failed at dusk. Do not replace the bulb.","Do not change the bulb. At dusk the lamp stopped working.","Do not","Please","dusk","dawn"),
("After the glaze sets, move the tray to the rack.","Move the tray to the rack once the glaze has set.","rack","bench","has set","starts dripping"),
("Replace the label on the left, leaving the right one alone.","Leave the right label unchanged and replace the left one.","right","upper","unchanged","blank"),
("The desk rejected the first proof because its border was missing.","The first proof lacked a border, so the desk rejected it.","rejected","approved","first","second"),
("The sample weighed 28 grams before drying.","Before it dried the sample weighed 28 grams.","28","82","grams","ounces"),
("Rename the output from rose to fern. Do not touch the input.","Keep the input unchanged. Rename the output from rose to fern.","rose to fern","fern to rose","unchanged","empty"),
("The morning count was disputed. It is still uncertain.","The count from this morning remains uncertain and was challenged.","uncertain","confirmed","morning","evening")]
def run_controls(live=False):
    data=[];truth=[]
    for src,pos,a,b,c,d in CONTROLS:
        assert a in pos and c in pos
        m=dict(text=src)
        wire=body(m)+" "+literal(m)
        for received,right in [(pos,True),(pos.replace(a,b),False),(pos.replace(c,d),False)]:
            data.append((m,wire,received));truth.append(right)
    r=evaluate(data,LAB/"grades"/"independent",live)
    hit=[r["judgments"][str(i)]["right"] for i in range(len(data))]
    return dict(positive=sum(hit[::3]),negative=sum(not v for i,v in enumerate(hit) if i%3),errors=[i for i,(a,b) in enumerate(zip(hit,truth)) if a!=b])
if __name__=="__main__":print(run_controls("live" in sys.argv))
