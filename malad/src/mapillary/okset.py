# okset.py tag : crops marked on the review sheets (sel_<tag>.txt: "sheet dispW" header lines, then "id x0 y0 x1 y1") -> ok_<tag>.json [[k,[fractions]]]
import sys,json,cv2
tag=sys.argv[1];K=json.load(open(f'cand_{tag}.json'));N=72;W=1990;rh=172;mw=480;pos={}
for s in range(0,len(K),N):
    x=0;j=0
    for k in range(s,min(len(K),s+N)):
        h,w=cv2.imread(K[k]['f']).shape[:2];q=min((rh-20)/h,mw/w);w,h=int(w*q),int(h*q)
        if x+w+8>W:j+=1;x=0
        pos[k]=(x,j*rh+16,w,h);x+=w+8
out=[];sc=1
for l in open(f'sel_{tag}.txt'):
    v=l.split()
    if not v:continue
    if v[0]=='sheet':sc=W/float(v[2]);continue
    k=int(v[0]);x,y,w,h=pos[k];c=[(float(v[1])*sc-x)/w,(float(v[2])*sc-y)/h,(float(v[3])*sc-x)/w,(float(v[4])*sc-y)/h]
    if min(c)<-.06 or max(c)>1.06 or c[2]-c[0]<.05 or c[3]-c[1]<.05:print('check',k,[round(a,2) for a in c])
    out.append([k,[round(min(1,max(0,a)),4) for a in c]])
json.dump(out,open(f'ok_{tag}.json','w'));print(len(out),'boards')
