# audit.py tag [seed] : the same ordinary streets each time, plus four name boards -> kl/<tag>1..3.png
import json,random,math,subprocess,sys
T=sys.argv[1];sd=int(sys.argv[2]) if len(sys.argv)>2 else 4
R=json.load(open('../roads.json'));random.seed(sd);A=[]
for cls,n in((2,1),(3,3),(4,2),(5,2)):
    c=[q for q in R if q[2]==cls and len(q[5])>=6 and abs(q[5][0])<28000 and abs(q[5][1])<28000]
    for q in random.sample(c,n):
        p=[v/10 for v in q[5]];i=len(p)//4*2;A.append(f"c{cls}_{len(A)}:{p[i-2]},2.4,{p[i-1]},{p[i]},3.2,{p[i+1]},64,16")
X=json.load(open('../extra.json'));random.seed(sd+5);S=[]
for k in('soc','school','worship','hospital'):
    q=random.choice([q for q in X['names'] if q[7]==k and abs(q[1])<30000]);a=q[3]/100;x,z=q[1]/10,q[2]/10;S.append(f"n_{k}:{x+math.sin(a)*13+math.cos(a)*5:.1f},2.4,{z+math.cos(a)*13-math.sin(a)*5:.1f},{x},{2.5+q[6]/300:.1f},{z},62,14");print(q)
ps=[subprocess.Popen(['bash','ref/shots.sh',f'kl/{T}{k+1}.png']+v) for k,v in enumerate([A[:4],A[4:],S])];[p.wait() for p in ps]
