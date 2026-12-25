import json,os
D=os.path.dirname(os.path.abspath(__file__))+'/';O='/home/user/agent-poc-project/malad/'
K={'t','full','v'};cl=lambda q:{a:b for a,b in q.items() if a not in K}
V={}
for n in 'swift venue tucson nano auto bus lorry mini bike scoot'.split():
    j=json.load(open(D+'out/%s.json'%n));o={'len':j['len'],'w':j['w'],'h':j['h'],'hi':cl(j['hi'])}
    if n not in('swift','nano'):o['mid']=cl(j['mid'])
    if n=='swift':o.pop('hi')
    if n in('swift','venue','tucson','auto'):o['wh']=j['wh'];o['body']=cl(j['body']);o['wheel']=[cl(w) for w in j['wheel']]
    V[n]=o
json.dump(V,open(O+'veh.json','w'),separators=(',',':'));os.system('cp %satlas.webp %svatlas.webp'%(D,O));print({n:len(json.dumps(v))//1000 for n,v in V.items()},os.path.getsize(O+'veh.json'))
