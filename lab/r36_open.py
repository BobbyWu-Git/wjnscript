"""One reader for both: a line about the shared repository, or an open line about anything else.
A repository line is read as before and wins. Round 36 tried four first words, round 37 and this file use nine."""
from r35_codec import unwords
import wjnopen
def read(rev,line,nm):
    """('repository', event) or ('open', first word, text)"""
    try:return 'repository',unwords(rev,line,nm)
    except (KeyError,ValueError,IndexError,TypeError):return ('open',*wjnopen.parse(line))
if __name__=='__main__':
    from r35_test_data import deck,nm,P
    from counters import counts
    from r36_count import REACT
    for x,p in zip(deck,P):
        for k in('seen','wrote'):assert read(x[1],p[k],nm)==('repository',x)
    bad=('bug','bug:','bug: ','hello: text','bug no_such_name: text','run no_such_name','bug: a\nb')
    for b in bad:
        try:read('Z',b,nm)
        except ValueError:continue
        raise SystemExit('accepted '+b)
    print('60 repository lines read as before,',len(bad),'bad lines refused')
    for k,a in REACT:print(counts(a),k,a)
    print('same facts as megacave: new reference, re-render, useMemo')
    for a in('bug: new ref, re-render. useMemo','New ref, re-render. `useMemo`.'):print(counts(a),a)
    print('same facts as ultra: also the inline object prop')
    print(counts('bug: inline object prop, new ref, re-render. useMemo'),'bug: inline object prop, new ref, re-render. useMemo')
    assert read('Z','bug: new ref, re-render. useMemo',nm)==('open','bug','new ref, re-render. useMemo')
