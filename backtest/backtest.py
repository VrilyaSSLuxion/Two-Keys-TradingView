"""Two Keys, 1:1 aus dem Pine-Code nachgebaut. Aufruf: python backtest.py daten/xauusd_h1_raw.json"""
import json,sys,csv,io
from collections import defaultdict
def load(p):
    s=json.load(open(p,encoding='utf8'))['result']
    rows=list(csv.DictReader(io.StringIO(s)))
    b=[(r['time'],float(r['open']),float(r['high']),float(r['low']),float(r['close'])) for r in rows]
    return sorted(b)
def run(b,la=3.5,al=14,side=12,win=24,mode='two',hard=False,start='2020-05',end='2099'):
    d=0;best=trail=atr=None;trs=[];turn=None;wait=False
    hp=lp=None;bd=0;bbar=None;pos=None;out=[];turns=sig=imm=0;stale=[]
    for i,(t,o,h,l,c) in enumerate(b):
        pc=b[i-1][4] if i else None
        tr=h-l if i==0 else max(h-l,abs(h-pc),abs(l-pc))
        if atr is None:
            trs.append(tr)
            if len(trs)==al: atr=sum(trs)/al
        else: atr=(atr*(al-1)+tr)/al
        oldtrail=trail;turned=False
        if atr is not None:
            g=la*atr
            if d==0:
                d=1 if c>=o else -1;best=h if d==1 else l;trail=best-d*g
            elif d==1:
                best=max(best,h);trail=max(trail,best-g)
                if c<trail: turned=True;d=-1;best=l;trail=l+g
            else:
                best=min(best,l);trail=min(trail,best+g)
                if c>trail: turned=True;d=1;best=h;trail=h-g
        if i>=2*side:
            w=b[i-2*side:i+1];H=b[i-side][2];L=b[i-side][3]
            if H==max(x[2] for x in w): hp=H
            if L==min(x[3] for x in w): lp=L
        if hp is not None and c>hp: bd=1;hp=None;bbar=i
        elif lp is not None and c<lp: bd=-1;lp=None;bbar=i
        # fester Stop beim Broker auf der Linie der letzten geschlossenen Kerze
        if hard and pos and (l<=oldtrail if pos[0]==1 else h>=oldtrail):
            px=min(o,oldtrail) if pos[0]==1 else max(o,oldtrail)
            out.append((*pos,t,px));pos=None
        s=False
        if turned:
            if pos: out.append((*pos,t,c));pos=None
            turn=i;wait=True;turns+=1
        if wait and i-turn>win: wait=False
        if wait and (bd==d or mode=='line'):
            s=True;wait=False;sig+=1
            if i==turn: imm+=1;stale.append(i-(bbar if bbar is not None else i))
        if s: pos=(d,t,c,abs(c-trail))
    out=[x for x in out if start<=x[1][:7]<=end]
    return out,turns,sig,imm,stale
def stats(name,o,cost=.25,show=True):
    p=[x[0]*(x[5]-x[2])-cost for x in o]
    w=[x for x in p if x>0];l=[-x for x in p if x<=0]
    eq=pk=1.;dd=0
    for q,x in zip(p,o):
        eq*=1+q/x[2];pk=max(pk,eq);dd=max(dd,1-eq/pk)
    R=[q/x[3] for q,x in zip(p,o)]
    pf=sum(w)/sum(l)
    print(f"{name:34} n={len(o):4} win={len(w)/len(p):5.1%} avgW/avgL={sum(w)/len(w)/(sum(l)/len(l)):.2f} PF={pf:.2f} USD/oz={sum(p):8.0f} 10k->{10000*eq:7.0f} maxDD={dd:5.1%} avgR={sum(R)/len(R):+.3f} schlechtester={min(R):.2f}R")
if __name__=='__main__':
    b=load(sys.argv[1]);print(len(b),b[0],b[-1])
    x=[y for y in b if y[0]>='2020-05'];print('halten 10k ->',round(10000*x[-1][4]/x[0][1]), 'ab',x[0][0])
    o,t,s,im,st=run(b);print('Wechsel',t,'Signale',s,'sofort',im);st.sort();print('Alter des Bruchs bei Sofortsignal: Median',st[len(st)//2],'max',st[-1],'>24:',sum(k>24 for k in st))
    stats('Two Keys',o);stats('nur long',[q for q in o if q[0]==1]);stats('nur short',[q for q in o if q[0]==-1])
    stats('nur Linie',run(b,mode='line')[0]);stats('fester Stop auf Linie',run(b,hard=True)[0])
    for c in (0,.5,1.):stats(f'Kosten {c}',o,c)
    ys=sorted({q[1][:4] for q in o})
    for y in ys:stats(y,[q for q in o if q[1][:4]==y])
    print('ohne die besten 10:');q=sorted(o,key=lambda q:q[0]*(q[5]-q[2])/q[2])[:-10];stats('ohne Top 10',sorted(q,key=lambda q:q[1]))
    for la in(2.5,3,3.5,4,4.5):
        for sd in(8,12,16):stats(f'ATR {la} Swing {sd}',run(b,la=la,side=sd)[0])
    print('Trades April 2025');[print(q) for q in o if '2025-04-0'<=q[1]<'2025-04-30']
