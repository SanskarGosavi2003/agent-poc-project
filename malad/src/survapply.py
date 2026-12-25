# survapply.py: street-photo survey rows -> buildings.json (floors, type, wall colour, roof, sites, plots that are really empty) and survey.json (road edges)
import json,subprocess,math,glob,collections,os
import numpy as np
W='/home/user/agent-poc-project/malad/';os.chdir('/home/user/agent-poc-project')
TAGS=[('s1',1),('s2',1),('lk',1),('mx',1),('wa',1),('wb',1),('ea',1),('ee',1)]   # 0: building ids not confirmed yet, road rows only
M={}
for f in glob.glob('/tmp/claude-0/s/559722869345/scratchpad/mly/meta_*.json'):M.update(json.load(open(f)))
def rot(v):
    v=np.array(v,float);t=np.linalg.norm(v);k=v/(t or 1);K=np.array([[0,-k[2],k[1]],[k[2],0,-k[0]],[-k[1],k[0],0]]);return np.eye(3)+math.sin(t)*K+(1-math.cos(t))*K@K
B=json.load(open(W+'buildings.json'));R=json.load(open(W+'roads.json'));E=collections.defaultdict(dict);n=collections.Counter()
T={'flats':1,'shopsflats':1,'shops':5,'shed':4,'hut':0,'tower':2,'office':3,'bungalow':5,'mosque':6,'temple':6,'church':6,'warehouse':4,'factory':4,'building_site':1}
SEEN=set()
for t,okb in TAGS:
    q=subprocess.run(['git','show',f'origin/claude/malad-survey-{t}:malad/survey/{t}/survey_{t}.json'],capture_output=True,text=True).stdout
    if t=='ee':q=open(W+'survey/ee/survey_ee.json').read()
    if not q:continue
    d=json.loads(q);mx=str(d.get('version',''))
    if 'WITHDRAWN' in mx:okb=0
    for i,v in (d['b'].items() if okb else []):
        i=int(i);b=B[i];n[t+' rows']+=1
        if (v.get('sure') or 0)<2 or 9376<=i<=9385:continue
        if v.get('type')=='empty':
            if i>9385 and b[1]<=75:b[5]=[-36300,-20900,-36298,-20900,-36298,-20898];b[1]=5;b[0]=0;n['removed']+=1
            continue
        F=v.get('floors')
        if F:
            h=round((F*3.05+(.6 if v.get('ground')=='shops' else .1))*10)
            if v.get('type') in('shed','hut') and F==1:h=min(h,40)
            if any(w in str(v.get('note','')).lower() for w in('cut off','hidden','at least','kept from the map','out of frame')):h=max(h,b[1])   # top not seen: a minimum
            n['height changed']+=abs(h-b[1])>15;b[1]=h
        SEEN.add(i)
        s=T.get(v.get('type'))
        if s is not None and not(b[0]==6 and s!=6):n['type changed']+=s!=b[0];b[0]=s
        while len(b)<7:b.append(0)
        b[7:]=[[v.get('wall') or 0,(1 if v.get('roof') in('sheet','tile') else 0)|(2 if v.get('type')=='building_site' else 0)|(4 if v.get('roof')=='flat' else 0)|(8 if v.get('age')=='old' else 0),v.get('trim') or 0]];n['described']+=1
    for e in d['e']:
        r=e.get('road');m=M.get(e.get('p'));
        if r is None or m is None or not m.get('computed_rotation') or r>=len(R):n['edge skipped']+=1;continue
        c=R[r][5];A=rot(m['computed_rotation']);h=A.T@np.array([0,0,1.]);dx=c[-2]-c[0];dz=c[-1]-c[1];al=(dx*h[0]-dz*h[1])/(math.hypot(dx,dz)*math.hypot(h[0],h[1])+1e-9)
        if abs(al)<.35:n['edge across']+=1;continue
        s=(1 if e.get('side')=='right' else -1)*(1 if al>0 else -1);E[r][s]=[e.get('edge'),e.get('footpath'),e.get('barrier')];E[r]['t']=1 if e.get('tone')=='brown' else 0;n['edges']+=1
# ids from 48000 are an earlier infill of roadside shops; street photos show 4 in 5 of them are footpath, trees or walls, so only those a photo confirms stay
for i in range(48000,len(B)):
    b=B[i]
    if i not in SEEN and b[5][0]!=-36300:b[5]=[-36300,-20900,-36298,-20900,-36298,-20898];b[1]=5;b[0]=0;n['infill removed']+=1
json.dump(B,open(W+'buildings.json','w'),separators=(',',':'),ensure_ascii=False)
# the GMLR flyover has opened since these photos (22 Oct 2026): its work barricades are gone
for i in(11046,11296,11306,11548,11914,11863):
    for v in E.get(str(i),E.get(i,{})).values():
        if isinstance(v,list) and v[2]=='yellowbmc':v[:]=['yellowblack','none','none']
json.dump(E,open(W+'survey.json','w'),separators=(',',':'));print(dict(n))
