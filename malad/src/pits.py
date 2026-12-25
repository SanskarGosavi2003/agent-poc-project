# fill false holes: ground zeroed under small inland ponds on high ground
import json,collections,sys
F='/home/user/agent-poc-project/malad/base.json'
b=json.load(open(F));HX,HZ=b['half'];G,NX,NZ=b['grid'];T=b['terrain']
low=[t<=5 for t in T];seen=set();fix=[]
for s in range(len(T)):
    if not low[s] or s in seen:continue
    st=[s];seen.add(s);C=[]
    while st:
        k=st.pop();C.append(k);i,j=k%NX,k//NX
        for a,c in((1,0),(-1,0),(0,1),(0,-1)):
            if 0<=i+a<NX and 0<=j+c<NZ:
                q=(j+c)*NX+i+a
                if low[q] and q not in seen:seen.add(q);st.append(q)
    S=set(C);far=set()
    for k in C:
        i,j=k%NX,k//NX
        for a in range(-3,4):
            for c in range(-3,4):
                if 0<=i+a<NX and 0<=j+c<NZ and max(abs(a),abs(c))==3:
                    q=(j+c)*NX+i+a
                    if q not in S:far.add(q)
    m=sorted(T[q] for q in far)[len(far)//2]/10 if far else 0
    x=sum(k%NX for k in C)/len(C)*G-HX;z=sum(k//NX for k in C)/len(C)*G-HZ
    if m>6:print(len(C),'cells at',round(x),round(z),'median ground around',m);fix.append(S)
for i,w in enumerate(b['water']):
    c=w[-1] if isinstance(w[-1],list) else w
    print('water',i,str(w)[:90],len(c))
if '--write' in sys.argv:
    for S in fix:
        grow=set(S)
        for _ in range(2):
            grow|={q for k in grow for a in(-1,0,1) for c in(-1,0,1) if 0<=k%NX+a<NX and 0<=k//NX+c<NZ for q in[(k//NX+c)*NX+k%NX+a]}
        I=sorted(grow)
        rim=[T[q] for k in I for a in(-1,0,1) for c in(-1,0,1) if 0<=k%NX+a<NX and 0<=k//NX+c<NZ for q in[(k//NX+c)*NX+k%NX+a] if q not in grow]
        v={k:sum(rim)/len(rim) for k in I}
        for _ in range(600):
            for k in I:
                i,j=k%NX,k//NX;n=[(j+c)*NX+i+a for a,c in((1,0),(-1,0),(0,1),(0,-1)) if 0<=i+a<NX and 0<=j+c<NZ]
                v[k]=sum(v.get(q,T[q]) for q in n)/len(n)
        for k in I:T[k]=round(v[k])
    json.dump(b,open(F,'w'),separators=(',',':'));print('written',len(fix))
    # inland ponds sit on their own hillside level; buildings follow the repaired ground
    def ter(x,z):
        u=min(max((x+HX)/G,0),NX-1.001);v=min(max((z+HZ)/G,0),NZ-1.001);i=int(u);j=int(v);f=u-i;g=v-j
        a,p,c,d=T[j*NX+i],T[j*NX+i+1],T[(j+1)*NX+i],T[(j+1)*NX+i+1]
        return (a+(p-a)*f+(c-a)*g if f+g<1 else d+(c-d)*(1-f)+(p-d)*(1-g))/10
    def ins(P,x,z):
        q=False;j=len(P)-1
        for i in range(len(P)):
            A,B=P[i],P[j]
            if (A[1]>z)!=(B[1]>z) and x<(B[0]-A[0])*(z-A[1])/(B[1]-A[1])+A[0]:q=not q
            j=i
        return q
    W=[]
    for w in b['water']:
        P=[(w[i]/10,w[i+1]/10) for i in range(0,len(w),2)]
        L=min(ter(*p) for p in P)-.3
        if L<3:W.append(0);continue
        W.append(round(L,1))
        for j in range(NZ):
            for i in range(NX):
                if ins(P,i*G-HX,j*G-HZ):T[j*NX+i]=round((L-1)*10)
    b['waterY']=W;print('water levels',W)
    json.dump(b,open(F,'w'),separators=(',',':'))
    BF=F.replace('base','buildings');D=json.load(open(BF));k=None if isinstance(D,list) else list(D)[0]
    BL=D if k is None else D[k];n=0
    for q in BL:
        c=q[5];x=sum(c[::2])/len(c)*.2;z=sum(c[1::2])/len(c)*.2;y=min(ter(c[i]/10,c[i+1]/10) for i in range(0,len(c),2))
        if q[2]/10<y-2.5:q[2]=round(y*10);n+=1
    print('buildings lifted',n,'of',len(BL))
    json.dump(D,open(BF,'w'),separators=(',',':'),ensure_ascii=False)
