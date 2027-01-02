"""Round 36, free count. The React example and a tight hand-written classical Chinese version of the 60 messages. No model."""
import json
from pathlib import Path
from r35_test_data import deck,nm,ix,P
from r35_codec import unwords,words
from counters import counts
D=Path(__file__).parent/'round18'
REACT=[('caveman','New object ref each render, so React re-renders. Wrap the prop in `useMemo`.'),('ultra','Inline object prop, new ref, re-render. `useMemo`.'),('megacave','新參照致重繪。`useMemo`。')]
# Worded by hand for this count, in the form of our language. Our program cannot make or check them: no shared repository.
OURS=['bug prop: new object ref each render, so React re-renders. Wrap in useMemo.','bug prop: inline object, new ref, re-render. useMemo.','bug prop: new ref each render. useMemo.']
WHY={3:'修剪遺 tab 與換行',5:'逐等號而分，壞嵌套之值',6:'外圍空白必除',10:'唯去空格，標籤留 tab',11:'唯首等號分值',17:'截斷使負偏移入次分',19:'取絕對值，逆午夜前之偏移',20:'負偏移必下捨',23:'缺時區 fixture',29:'有效之零成預設值',30:'唯缺讀數須預設',34:'布林與負值過驗證',35:'布林永不可為讀數',40:'切片遺每對之舊讀數',41:'排序改首現之序',42:'首現必定序',49:'奇長序列失重疊對，八之整倍多一頁',50:'空輸入生一頁',51:'鄰對必重疊',52:'匯出契約與樣本相悖',56:'空報告須零頁'}
def mega(i,row,help):
    k,r,s,why,n=row;rev='' if help else ix.rev[r]
    tests=lambda s:nm.target(s) if help else ' '.join(ix.rows[t] for t in ix.scopes(s)) if s!='*' else ''
    t='全部' if s=='*' else tests(s) if s and k not in('test','finding') else ''
    if k=='order':x='試 '+t if s!='*' else '試全部'
    elif k=='question':x=t+' 過否？'
    elif k=='done':x='已修 '+nm.of[ix.changed[r]]
    elif k=='blocked':x=t+' 阻：'+WHY[i]
    elif k=='reason':x='改 '+t+'：'+WHY[i]
    elif k=='ruling':x='拒 '+t+'：'+WHY[i]
    elif k=='handoff':x='審'+('測試日誌' if s=='*' else ' '+t if s else '補丁')
    elif k=='finding':x=' '.join(nm.of[f] for f,_ in ix.findings(s))+'：'+WHY[i]
    else:
        gs=ix.testrows(s);bad=[(f,fs) for f,fs in gs if fs]
        x='全部過' if s[0]=='*' else ' '.join(nm.of[f] for f,_ in gs)+' 過' if not bad else (' '.join(nm.of[f] for f,fs in gs if not fs)+' 過，' if len(bad)<len(gs) else '')+'，'.join((nm.of[f]+' '+' '.join(nm.case[t][1] for t in fs) if help else ' '.join(ix.rows[t] for t in fs)) for f,fs in bad)+' 敗'
    return (rev+' ' if rev else '')+x+('。' if n else '')+n
def tot(v):return [sum(c) for c in zip(*map(counts,v))]
if __name__=='__main__':
    D.mkdir(exist_ok=True);out={'react':[],'sixty':{}}
    for k,a in REACT+[('ours, by hand',x) for x in OURS]:out['react'].append([k,a,counts(a)]);print(counts(a),k,a)
    for x in OURS:
        try:unwords('Z',x,nm);print('program reads it')
        except Exception as e:print('our program refuses it:',type(e).__name__,e)
    L=dict(normal=[p['normal'] for p in P],ultra=[p['ultra'] for p in P],ultra_help=[p['ultra_same'] for p in P],mega=[mega(i,x,False) for i,x in enumerate(deck,1)],mega_help=[mega(i,x,True) for i,x in enumerate(deck,1)],wjn_wrote=[words(x,nm) for x in deck],wjn_read=[words(x,nm,True) for x in deck])
    for k,v in L.items():out['sixty'][k]=tot(v);print(f'{k:12}',tot(v))
    kinds={}
    for i,(x,m,u,w) in enumerate(zip(deck,L['mega_help'],L['ultra_help'],L['wjn_read']),1):
        a=kinds.setdefault(x[0],[0]*4);a[0]+=1
        for j,y in enumerate((w,m,u),1):a[j]+=counts(y)[0]
        if counts(m)[0]<counts(w)[0]:print(i,counts(w)[0],counts(m)[0],m,'|',w)
    print(kinds);out['kinds']=kinds
    (D/'count.json').write_bytes((json.dumps(out,ensure_ascii=False,indent=1)+'\n').encode())
    (D/'hand.txt').write_bytes(('\n'.join(f'{i}. {a} || {b}' for i,(a,b) in enumerate(zip(L['mega'],L['mega_help']),1))+'\n').encode())
