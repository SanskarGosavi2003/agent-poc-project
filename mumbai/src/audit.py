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
'Western Railway Headquarters':('Western Railway Headquarters','R','outline from the map, look from general knowledge'),
'Eros Cinema':('Eros Cinema','R','outline from the map, look from general knowledge'),
'Oval Maidan':('Oval Maidan','R','outline from the map, look from general knowledge'),
'Azad Maidan':('Azad Maidan','R','outline from the map, look from general knowledge'),
'Jehangir Art Gallery':('Jehangir Art Gallery','R','outline from the map, look from general knowledge'),
'National Gallery of Modern Art':('National Gallery of Modern Art','R','outline from the map, look from general knowledge'),
'Horniman Circle':('Horniman Circle','R','outline from the map, look from general knowledge'),
'Reserve Bank of India':('Reserve Bank of India','R','outline from the map, look from general knowledge'),
'Bombay Stock Exchange':('Bombay Stock Exchange','R','outline from the map, look from general knowledge'),
'St Thomas Cathedral':('St Thomas Cathedral','R','outline from the map, look from general knowledge'),
'Old Customs House':('Old Customs House','R','outline from the map, look from general knowledge'),
'Mumbai Mint':('Mumbai Mint','R','outline from the map, look from general knowledge'),
'General Post Office':('General Post Office','R','outline from the map, look from general knowledge'),
'Ballard Estate Port Trust':('Ballard Estate Port Trust','R','outline from the map, look from general knowledge'),
'Leopold Cafe':('Leopold Cafe','R','outline from the map, look from general knowledge'),
'Colaba Causeway Cusrow Baug':('Colaba Causeway Cusrow Baug','R','outline from the map, look from general knowledge'),
'Afghan Church':('Afghan Church','R','outline from the map, look from general knowledge'),
'Sassoon Dock':('Sassoon Dock','R','outline from the map, look from general knowledge'),
'Radio Club':('Radio Club','R','outline from the map, look from general knowledge'),
'Mantralaya':('Mantralaya','R','outline from the map, look from general knowledge'),
'Air India Building':('Air India Building','R','outline from the map, look from general knowledge'),
'Trident Oberoi Nariman Point':('Trident Oberoi Nariman Point','R','outline from the map, look from general knowledge'),
'Express Towers':('Express Towers','R','outline from the map, look from general knowledge'),
'NCPA':('NCPA','R','outline from the map, look from general knowledge'),
'World Trade Centre Cuffe Parade':('World Trade Centre Cuffe Parade','R','outline from the map, look from general knowledge'),
'Wankhede Stadium':('Wankhede Stadium','R','outline from the map, look from general knowledge'),
'Brabourne Stadium':('Brabourne Stadium','R','outline from the map, look from general knowledge'),
'Marine Drive':('Marine Drive','R','front row of buildings'),
'Taraporewala Aquarium':('Taraporewala Aquarium','R','outline from the map, look from general knowledge'),
'Girgaon Chowpatty':('Girgaon Chowpatty','R','outline from the map, look from general knowledge'),
'Metro INOX Cinema':('Metro INOX Cinema','R','outline from the map, look from general knowledge'),
'Mumbai Police Headquarters':('Mumbai Police Headquarters','R','outline from the map, look from general knowledge'),
'JJ School of Art':('JJ School of Art','R','outline from the map, look from general knowledge'),
'Times of India Building':('Times of India Building','R','outline from the map, look from general knowledge'),
'Cama Hospital':('Cama Hospital','R','outline from the map, look from general knowledge'),
"St Xavier's College":('St Xaviers College','R','outline from the map, look from general knowledge'),
'Jama Masjid':('Jama Masjid','R','outline from the map, look from general knowledge'),
'Zaveri Bazaar Mumbadevi Temple':('Zaveri Bazaar Mumbadevi Temple','R','outline from the map, look from general knowledge'),
'Mangaldas Market':('Mangaldas Market','R','outline from the map, look from general knowledge'),
'Minara Masjid':('Minara Masjid','R','outline from the map, look from general knowledge'),
'Royal Opera House':('Royal Opera House','R','outline from the map, look from general knowledge'),
'Mani Bhavan':('Mani Bhavan','R','outline from the map, look from general knowledge'),
'Babulnath Temple':('Babulnath Temple','R','outline from the map, look from general knowledge'),
'Walkeshwar Banganga':('Walkeshwar Banganga','R','outline from the map, look from general knowledge'),
'Hanging Gardens':('Hanging Gardens','R','outline from the map, look from general knowledge'),
'Kamala Nehru Park':('Kamala Nehru Park','R','outline from the map, look from general knowledge'),
'Raj Bhavan':('Raj Bhavan','R','outline from the map, look from general knowledge'),
'Antilia':('Antilia','R','outline from the map, look from general knowledge'),
'Mahalaxmi Temple':('Mahalaxmi Temple','R','outline from the map, look from general knowledge'),
'Mahalaxmi Racecourse':('Mahalaxmi Racecourse','R','outline from the map, look from general knowledge'),
'Mahalaxmi Dhobi Ghat':('Mahalaxmi Dhobi Ghat','R','outline from the map, look from general knowledge'),
'Mumbai Central Station':('Mumbai Central Station','R','outline from the map, look from general knowledge'),
'Gloria Church Byculla':('Gloria Church Byculla','R','outline from the map, look from general knowledge'),
'Bhau Daji Lad Museum':('Bhau Daji Lad Museum','R','outline from the map, look from general knowledge'),
'Byculla Zoo Rani Baug':('Byculla Zoo Rani Baug','R','outline from the map, look from general knowledge'),
'Magen David Synagogue':('Magen David Synagogue','R','outline from the map, look from general knowledge'),
'JJ Hospital':('JJ Hospital','R','outline from the map, look from general knowledge'),
'Nehru Centre Planetarium':('Nehru Centre Planetarium','R','outline from the map, look from general knowledge'),
'Nehru Science Centre':('Nehru Science Centre','R','outline from the map, look from general knowledge'),
'Atria Mall Worli':('Atria Mall Worli','R','outline from the map, look from general knowledge'),
'World One Lodha':('World One Lodha','R','outline from the map, look from general knowledge'),
'Worli Sea Face':('Worli Sea Face','R','front row of buildings'),
'Worli Fort':('Worli Fort','R','outline from the map, look from general knowledge'),
'Phoenix Palladium':('Phoenix Palladium','R','outline from the map, look from general knowledge'),
'Siddhivinayak Temple':('Siddhivinayak Temple','R','outline from the map, look from general knowledge'),
'Shivaji Park':('Shivaji Park','R','outline from the map, look from general knowledge'),
'Shivaji Mandir Dadar':('Shivaji Mandir Dadar','R','outline from the map, look from general knowledge'),
'Chaityabhoomi':('Chaityabhoomi','R','outline from the map, look from general knowledge'),
'Dadar station':('Dadar station','R','outline from the map, look from general knowledge'),
'Dadar Flower Market':('Dadar Flower Market','R','outline from the map, look from general knowledge'),
'Dadar TT Circle':('Dadar TT Circle','R','outline from the map, look from general knowledge'),
'Mahim Dargah':('Mahim Dargah','R','outline from the map, look from general knowledge'),
"Mahim Church St Michael's":('St Michaels Church Mahim','R','outline from the map, look from general knowledge'),
'Mahim Fort':('Mahim Fort','R','outline from the map, look from general knowledge'),
'KEM Hospital':('KEM Hospital','R','outline from the map, look from general knowledge'),
'Tata Memorial Hospital':('Tata Memorial Hospital','R','outline from the map, look from general knowledge'),
'Five Gardens':('Five Gardens','R','outline from the map, look from general knowledge'),
'Mount Mary Church':('Mount Mary Church','R','outline from the map, look from general knowledge'),
'Bandra Fort':('Bandra Fort','R','outline from the map, look from general knowledge'),
'Taj Lands End':('Taj Lands End','R','outline from the map, look from general knowledge'),
'Mannat Bandstand':('Mannat Bandstand','R','outline from the map, look from general knowledge'),
'Jio World Drive BKC':('Jio World Drive BKC','R','outline from the map, look from general knowledge'),
'Bharat Diamond Bourse':('Bharat Diamond Bourse','R','outline from the map, look from general knowledge'),
'National Stock Exchange':('National Stock Exchange','R','outline from the map, look from general knowledge'),
'Mumbai Airport T2':('Mumbai Airport T2','R','the map has no outline of it; size from published figures'),
'Juhu Beach':('Juhu Beach','R','outline from the map, look from general knowledge'),
'ISKCON Juhu':('ISKCON Juhu','R','outline from the map, look from general knowledge'),
'Prithvi Theatre':('Prithvi Theatre','R','outline from the map, look from general knowledge'),
'IIT Bombay Main Building':('IIT Bombay Main Building','R','outline from the map, look from general knowledge'),
'Powai Lake':('Powai Lake','R','outline from the map, look from general knowledge'),
'Film City':('Film City','R','outline from the map, look from general knowledge'),
'Kanheri Caves':('Kanheri Caves','R','outline from the map, look from general knowledge'),
'Global Vipassana Pagoda':('Global Vipassana Pagoda','R','outline from the map, look from general knowledge'),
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
