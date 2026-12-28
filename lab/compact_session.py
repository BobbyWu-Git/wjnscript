"""Same ten rosters, new wire. Receiver and sender reads always reported separately."""
import sys
from sessions import *
import channel
INFO="=slots then id body lines. +parentCRC slot:id sets, empty id removes. Bad parent: FULL.\n"
def new_channel(mode,compact_input=False,drop=False):
    docs=allrows(mode);en=allrows("english")
    output=[]
    for i in range(10):
        steps=list(trace(i));prev=peer=None
        sender=[];recipient=[]
        for turn,state in enumerate(indexed(docs,steps)):
            msg=channel.full(state) if not prev else channel.delta(prev,state)
            if compact_input:
                # Both peers retain the same catalog. Producer receives references for known cases.
                if not prev:sender.append(size(plain(docs,steps[0])))
                else:sender.append(size(msg))
            recipient.append(size(msg))
            if drop and turn==15:peer=None
            try:peer=channel.apply(peer,msg)
            except NeedSnapshot:
                if not drop or turn!=15:raise
                sender.append(size("FULL"))
                msg=channel.full(state)
                recipient.append(size(msg));peer=channel.apply(None,msg)
            assert state==peer
            prev=state
        if not compact_input:sender.append(observations(steps,en))
        info=size(INFO+legend(mode))
        output.append(dict(sender=add(*sender),receiver=add(*recipient),both=add(*sender,*recipient,info,info)))
    return output
def run(modes):
    p=B/"channel.json";res=json.loads(p.read_text()) if p.exists() else {}
    for mode in modes:
        res[mode]={}
        for k in ("matched","both","lost"):
            data=new_channel(mode,k=="both",k=="lost")
            res[mode][k]=data
        print(mode,{k:add(*(r["both"] for r in v)) for k,v in res[mode].items()},flush=True)
    p.write_text(json.dumps(res,indent=1)+"\n")
if __name__=="__main__":run(sys.argv[1:] or ["english","ultra","r2event"])
