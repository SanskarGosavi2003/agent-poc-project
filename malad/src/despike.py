# clipping buildings to the roads can leave zero-width spikes: invisible, but solid. Remove them, keep every index.
import json,math
P='../ph/buildings_clip.json';J=json.load(open(P));B=J if isinstance(J,list) else J.get('b') or J['buildings'];nb=ns=0;far=0
def clean(c):
    p=[(c[i],c[i+1]) for i in range(0,len(c),2)];n0=len(p);reach=0;go=True
    while go and len(p)>3:
        go=False
        for i in range(len(p)):
            a,b,d=p[i-1],p[i],p[(i+1)%len(p)];u=(b[0]-a[0],b[1]-a[1]);v=(d[0]-b[0],d[1]-b[1]);lu=math.hypot(*u);lv=math.hypot(*v)
            if lu<.5: del p[i];go=True;break
            if lv<.5: continue
            dot=(u[0]*v[0]+u[1]*v[1])/lu/lv
            # width of the sliver at the shorter side, in dm
            w=abs(u[0]*v[1]-u[1]*v[0])/max(lu,lv)
            if dot<-.96 and w<4: reach=max(reach,min(lu,lv));del p[i];go=True;break
    return [t for q in p for t in q],n0-len(p),reach
for b in B:
    c,k,re=clean(b[5])
    if k and re: nb+=1;ns+=k;far=max(far,re)
    if len(c)>=6: b[5]=c
print('buildings with spikes',nb,'points removed',ns,'longest m',far/10)
json.dump(J,open(P,'w'),separators=(',',':'),ensure_ascii=False)
