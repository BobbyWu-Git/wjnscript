"""Price before dispatch. No models or network. Use only cached tokenizers and pre-existing candidate proposals."""
from r32_source import *
from collections import Counter
import csv,io
from r31_plan import COMMON,POS,NAMES as NEWNAME
# Single words and familiar compounds for the new senses. Alternatives are hypotheses, not certified translations.
MORE={
'Chinese':"""above上 absent无 accepted接受 actual实际 affects影响 again又 against对 all全 angle角 answer答 archived存档 around绕 assess评 automatic自动 back回 base底 before前 behind后 below下 bench台 best最 between间 black黑 blank空 board板 boat船 boats船 both两 bow船头 bring带 card卡 caught卡住 center中 change改 changed改 check查 checking检查 clean净 clear清 clock钟 compare比 comparison比较 complete完 confirmation确认 confirmed确认 confirms确认 continuous连续 copy抄 corrected更正 correctly正确 count数 crossed过 deleting删除 despite虽 difference差 display显示 down下 duplicate重复 during时 each各 entry项 error误 extra额外 fastest最快 filter筛 final末 finish终点 first首 fitted装好 flag旗 flower花 focus焦点 folded折叠 found发现 frame帧 gap距 half半 hull船体 identical同 if若 image图 including含 initial初 inside内 inward向内 joint并列 judge裁判 kept保留 lamp灯 large大 leaves叶 line线 lost失去 manual手动 mark标 mirror镜 missing缺 mounted装 moving移 next下 north北 now现 omitted漏 only仅 order顺序 original原 outward向外 place名 position位 practice练习 prepare准备 preserve留 preview预览 program程序 question问 raised举起 raising升高 raw原始 read读 receiver对方 record记 recorded记录 red红 replay回放 reset重置 results结果 retain保留 returned返回 review复核 row行 same同 saw看到 scored计分 separate分开 shorter较短 shows显示 side侧 silver银 single单 skipped跳过 small小 start起 started开始 still仍 stopped停 strip条 sugar糖 time时 times时间 total总 trial试验 turn转 under下 view视角 visible可见 water水 west西 when时 whether是否 white白 whole整 with与 wrong错 yellow黄 yesterday昨""",
'Japanese':"""above上 again再 all全 answer答 behind裏 below下 between間 black黒 boat舟 both両 change変更 clock時計 confirmed確認 correctly正しく difference差 down下 each各 entry項 error誤 final最後 first初 flag旗 flower花 gap隙間 half半 image画像 inside内 lamp灯 leaves葉 line線 mirror鏡 missing欠 next次 north北 now今 onlyのみ original元 order順 position位置 question問 red赤 row行 same同 side横 silver銀 start始め time時 total計 turn回 water水 west西 white白 wrong誤り yellow黄 yesterday昨日""",
'Korean':"""above위 again또 all모두 answer답 below아래 between사이 boat배 both둘 change변경 clock시계 count수 difference차이 down아래 each각 end끝 first첫 flower꽃 inside안 line선 next다음 north북 now지금 only만 question질문 same같음 time시간 total합 water물 west서 white백 yesterday어제""",
'Spanish':"""above:arriba again:otra all:todo answer:respuesta behind:detrás below:bajo between:entre black:negro boat:barco both:ambos change:cambio clock:reloj compare:comparar count:cuenta difference:diferencia each:cada error:error final:final first:primero flower:flor image:imagen inside:dentro large:grande line:línea next:próximo now:ahora only:solo position:posición question:pregunta red:rojo same:igual side:lado small:pequeño time:tiempo total:total water:agua white:blanco yellow:amarillo yesterday:ayer""",
'German':"""again:wieder all:alle answer:Antwort below:unter between:zwischen black:schwarz boat:Boot both:beide clock:Uhr first:erste flower:Blume image:Bild line:Linie next:nächste now:jetzt only:nur question:Frage red:rot same:gleich time:Zeit water:Wasser west:West white:weiß yellow:gelb yesterday:gestern""",
'French':"""again:encore all:tout below:sous between:entre black:noir boat:bateau both:deux clock:horloge each:chaque first:premier flower:fleur line:ligne now:maintenant only:seulement question:question red:rouge same:même time:temps water:eau white:blanc yellow:jaune yesterday:hier""",
'Arabic':"""again:مجددًا all:كل answer:جواب before:قبل below:تحت between:بين boat:قارب both:كلا each:كل half:نصف image:صورة line:خط now:الآن only:فقط red:أحمر time:وقت water:ماء white:أبيض""",
'Russian':"""again:снова all:все answer:ответ before:до between:между boat:лодка both:оба final:итог first:первый half:половина line:линия now:сейчас only:только same:тот time:время water:вода yesterday:вчера""",
'Turkish':"""again:yine all:tüm answer:yanıt before:önce clock:saat first:ilk flower:çiçek line:çizgi now:şimdi only:sadece same:aynı time:zaman water:su yesterday:dün""",
'Vietnamese':"""again:lại answer:đáp before:trước between:giữa black:đen boat:thuyền each:mỗi flower:hoa now:nay only:chỉ red:đỏ water:nước white:trắng yesterday:qua""",
'Hindi':"""all:सब before:पहले below:नीचे black:काला boat:नाव flower:फूल half:आधा now:अब red:लाल time:समय water:जल white:सफेद"""}
LANG=['English','Chinese','Japanese','Japanese','Korean','German','Spanish','Vietnamese','Turkish','Arabic','Hindi','Latin']
def vocabulary():
    words=set()
    for k,v in get(Path('general/candidates.json')).items():
        for lang,x in zip(LANG,v.split('|')[:12]):
            if lang!='English' and x and x!=k and x.isalpha():words.add((k,lang,x))
    for l,group in MORE.items():
        for pair in group.split():
            m=re.fullmatch('([a-z]+):?(.+)',pair);assert m,pair
            k,x=m.groups()
            if x!=k:words.add((k,l,x))
    for pair in "left左 right右 turn转 in-front前 down下 high高 low低 rising升 blank空 two双 completed完 complete全 correct正 stop停 stopped停 distance距 after后 light灯 view看 count数 record记 start始 clear清 copy抄 move移 moved移 instead改 disputed争 judge裁 both皆 adjacent邻 replay重播 before前 mark标 red红 yellow黄 white白 silver银 black黑 side侧 timing计时 agreed同意 retained留 kept留 set设 above上 lower降 day日 today今 slower慢 fastest快 wrong错 missing缺 error误 actual实 unused未用 flag旗 result果 returned回 send送 bring带 difference差 add加 cut切 new新 second次 last末 already已 same同 original原 remaining余 again再 count总 within内 outside外 raised举 at-once即 together合 decide定 first先 no无 question问 confirmed确 confirm认 between间 extra多 pending待 each每 time时".split():
        m=re.fullmatch('([a-z-]+)(.+)',pair);words.add((m[1].replace('-',' '),'Chinese',m[2]))
    return sorted(words)
def price():
    # Never substitute a proper noun, quantity, unit, setting or literal notice.
    blocked=set('one two three four five six seven eight nine ten first second third both half twice a s mm seconds second meter number numbers'.split())
    data=notes()
    f=[re.sub(r'\x60[^\x60]*\x60','',x['facts']) for x in data]
    tab=[];used=set();eligible={}
    for eng,lang,x in vocabulary():
        if eng in blocked:continue
        rx=re.compile(r'(?<!\w)'+re.escape(eng)+r'(?!\w)',re.I)
        spots=[(v,m) for v in f for m in rx.finditer(v)]
        if not spots:continue
        a=ct(x);e=ct(eng)
        deltas=[[b-c for b,c in zip(ct(q[:m.start()]+x+q[m.end():]),ct(q))] for q,m in spots]
        # Also price the normal attached form for scripts without mandatory Latin spaces.
        fixed=list(deltas)
        if lang in ('Chinese','Japanese','Korean'):
            packed=[[b-c for b,c in zip(ct(q[:m.start()].rstrip(' ')+x+q[m.end():]),ct(q))] for q,m in spots]
            for j,v in enumerate(packed):
                if all(v[k]<=0 for k in (0,2,3)):deltas[j]=v
        d=[max(k) for k in zip(*deltas)]
        ok=all(a[k]==1 and a[k]<=e[k] and d[k]<=0 for k in [0,2,3])
        tab.append(dict(english=eng,source=lang,word=x,bare=a,base=e,max_delta=d,sites=len(spots),space_sensitive=any(any(r[k]>0 for k in (0,2,3)) for r in fixed),keep=ok))
        if ok:eligible.setdefault(x,[]).append([eng,lang])
    assert tab
    write(D32/'priced.json',tab);write(D32/'admitted.json',eligible)
    out=io.StringIO();w=csv.writer(out,lineterminator='\n')
    w.writerow(['English','Language','Word','Occurrences',*NAMES,*['max change '+k for k in NAMES],'admitted'])
    for v in tab:w.writerow([v['english'],v['source'],v['word'],v['sites'],*v['bare'],*v['max_delta'],v['keep']])
    save(D32/'priced.csv',out.getvalue())
    print('priced',len(tab),'admitted',len(eligible),'scripts represented',Counter(v['source'] for v in tab if v['keep']))
    print(' '.join(eligible))
if __name__=='__main__':price()
