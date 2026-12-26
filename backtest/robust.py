import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from backtest import *
b=load(sys.argv[1])
for sd in(6,7,9,10,11,12,13,14,15,18,20):stats(f'Swing {sd}',run(b,side=sd)[0])
o=run(b)[0]
R=[(q[0]*(q[5]-q[2])-.25)/q[3] for q in o];n=len(R);m=sum(R)/n;sd=(sum((r-m)**2 for r in R)/(n-1))**.5
print('t-Wert R',round(m/(sd/n**.5),2),'n',n)
P=[(q[0]*(q[5]-q[2])-.25)/q[2] for q in o];m=sum(P)/n;sd=(sum((r-m)**2 for r in P)/(n-1))**.5
print('t-Wert Prozent',round(m/(sd/n**.5),2))
s=mx=0
for p in P:
    s=s+1 if p<=0 else 0;mx=max(mx,s)
print('laengste Verlustserie',mx)
print('schlechter als -1.05R:',sum(r<-1.05 for r in R),'von Verlierern',sum(r<=0 for r in R))
# Repainting-Probe: abgeschnittene Historie muss dieselben fruehen Trades liefern
k=30000;cut=b[k][0];a=[q for q in o if q[4]<cut];c=run(b[:k])[0]
print('Abschneide-Probe identisch:',a==c,len(a),len(c))
