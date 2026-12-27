# audit.py [--offline]: rewrites the table of places in ../PLACES.md from what is really built (names in lm/*.js and landmarks.js) and what the site really serves. Run after every landmark and every publish. Stops if a model has no row here
import re,os,json,sys,hashlib,subprocess,urllib.request
H=os.path.dirname(os.path.abspath(__file__));P=H+'/../PLACES.md'
# place -> (model name in the code, P photo-matched / R rough, what is still open)
M={
'Gateway of India':('Gateway of India','P','plaza, sea wall and launches first version'),
'Taj Mahal Palace':('Taj Mahal Palace','P','sea front done; back and 1973 tower rough'),
'Chhatrapati Shivaji Maharaj Terminus':('Chhatrapati Shivaji Maharaj Terminus','P','outer long sides and back estimated'),
'BMC Headquarters':('BMC Headquarters','P','north end mirrored, courtyard side plain'),
'Regal Cinema':('Regal Cinema','P','back plain'),
'Army Navy Building':('Army and Navy Building','P','sides and back estimated'),
'David Sassoon Library':('David Sassoon Library','P','sides and back estimated'),
'Elphinstone College':('Elphinstone College','P','ground floor behind the trees, sides and back estimated'),
'Esplanade Mansion':('Esplanade Mansion','P','as it stands now, in scaffolding; sides estimated'),
'Kala Ghoda':('Kala Ghoda','R','horse statue estimated'),
'Vidhan Bhavan':('Vidhan Bhavan','P','as it stands now, nets on the tower; north and west sides estimated'),
'Flora Fountain':('Flora Fountain','P','back sides and the garden\'s far side estimated'),
'Bombay High Court':('Bombay High Court','P','Maidan side; north half mirrored, back and courts estimated'),
'Rajabai Clock Tower':('Rajabai Clock Tower and University Library','P','tower above 24 m; foot and library estimated'),
'University of Mumbai Fort':('University Convocation Hall','R',''),
'Churchgate station':('landmarks.js:CHURCHGATE','R','office block over the station'),
'Prince of Wales Museum (CSMVS)':('Chhatrapati Shivaji Maharaj Museum (CSMVS)','P','great dome height and the back estimated'),
'Asiatic Library Town Hall':('Asiatic Library (Town Hall)','P','sides and back estimated'),
'Crawford Market':('Crawford Market','R',''),
'Haji Ali Dargah':('Haji Ali Dargah','R','plan from the map, published heights; smaller parts from general knowledge'),
'Bandra-Worli Sea Link':('Bandra-Worli Sea Link','R','published dimensions, drivable; Worli tower positions not surveyed'),
'Bandra station':('landmarks.js:BANDRA','R',''),
}
X={'Royal Bombay Yacht Club':('Royal Bombay Yacht Club','P','corner tower position to be confirmed'),'Dhanraj Mahal':('Dhanraj Mahal','P','back plain')}
src={f:open(f'{H}/lm/{f}').read() for f in sorted(os.listdir(H+'/lm')) if re.fullmatch(r'-?\d+_-?\d+\.js',f)};old=open(H+'/landmarks.js').read()
built={n:f for f,t in src.items() for n in re.findall(r"name\('([^']+)'\)",t)}
rows={**M,**X};lost=[n for n in built if n not in[v[0] for v in rows.values()]];assert not lost,('built, but in no row',lost)
for k,(n,_,_) in rows.items():assert (n.split(':')[1] in old if n.startswith('landmarks.js') else n in built),(k,'has a row but no model')
# live? the parts drawn under each name here against those the site serves
subprocess.run(['node',H+'/lm/build.cjs'],check=True,capture_output=True);live={}
def groups(f,D):
    # model groups that belong to a name: found by running order of the FR(...) corner positions in the source
    return {(round(g[0],1),round(g[1],1),round(g[2],3)):hashlib.md5(json.dumps([[D['cols'][v] if i%9==8 else v for i,v in enumerate(g[3])]]).encode()).hexdigest() for g in D['g']}
if '--offline' not in sys.argv:
    for f,t in src.items():
        k=f[:-3];here=groups(f,json.load(open(f'{H}/../work/page/lm/{k}.json')))
        q=urllib.request.Request(f'https://mumbai3d.pages.dev/lm/{k}.json',headers={'User-Agent':'places-audit'})
        try:site=groups(f,json.load(urllib.request.urlopen(q,timeout=60)))
        except Exception as e:print('site not read for',k,e);continue
        cut=[(m.start(),m[1]) for m in re.finditer(r"name\('([^']+)'\)",t)]
        for i,(a,n) in enumerate(cut):
            body=t[a:cut[i+1][0] if i+1<len(cut) else None];c=re.search(r'FR\((-?[\d.]+),(-?[\d.]+)',body) or re.search(r'X=(-?[\d.]+),Z=(-?[\d.]+)',body) or re.search(r'kit\(((-?[\d.]+))',body)
            if not c:live[n]='?';continue
            z=(-1491 if c[1]==c[2] else round(float(c[1]),1),round(float(c[2]),1));h=[v for q,v in here.items() if q[:2]==z];s=[v for q,v in site.items() if q[:2]==z]   # kit(Z): the Kala Ghoda row, all on x -1491
            live[n]='yes' if h and h==s else 'older version' if n in json.dumps(t) and s else 'not yet'
KIND={'P':'**photo-matched**','R':'rough model'}
def cell(k):
    if k not in rows:return '| basic | yes |'
    n,s,o=rows[k];return f"| {KIND[s]}{'; '+o if o else ''} | {'yes' if n.startswith('landmarks.js') else live.get(n,'?')} |"
t=open(P).read();L=t.split('\n');a=next(i for i,l in enumerate(L) if l.startswith('## The 115 places'));b=next(i for i in range(a+1,len(L)) if L[i].startswith('## '))
names=[re.match(r'\| \d+ \| ([^|]+) \|',l)[1] for l in L[a:b] if re.match(r'\| \d+ \| ',l)];assert len(names)==115 and set(M)<=set(names),set(M)-set(names)
p=sum(v[1]=='P' for v in M.values());r=sum(v[1]=='R' for v in M.values())
T=[L[a],'',f'**{p} photo-matched, {r} rough models, {115-p-r} basic.** Written by mumbai/src/audit.py from the code and the published site; do not edit the table by hand.','','| # | Place | Status | Live |','|---|---|---|---|']+[f'| {i+1} | {n} {cell(n)}' for i,n in enumerate(names)]+['','Built as well, not among the 115:','','| Place | Status | Live |','|---|---|---|']+[f'| {k} {cell(k)}' for k in X]+['']
open(P,'w').write('\n'.join(L[:a]+T+L[b:]));print(p,'photo-matched',r,'rough',115-p-r,'basic');[print(f'{k:38}',cell(k)) for k in rows]
