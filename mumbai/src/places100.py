# places100.py : the important places of the city, ranked; finds each in the map data -> places100.json [rank, name, square, x, z, building indexes, how found]. Names only pick places; shapes come from the map and pictures.
import json,re,os
S=['0_-7','0_-6','-1_-6','-1_-7','0_-8','0_-5','0_-4','0_-3','1_-3','1_-4','0_-2','1_-2','0_-1','0_1','1_1','-1_1']
L='''Gateway of India|gateway of india
Taj Mahal Palace|taj mahal (palace|tower|hotel)|taj palace
Chhatrapati Shivaji Maharaj Terminus|chhatrapati shivaji (maharaj )?terminus
BMC Headquarters|brihanmumbai (municipal|mahanagar).*(head|build|corp)|bmc head|municipal corporation building
Flora Fountain|flora fountain
Bombay High Court|high court
Rajabai Clock Tower|rajabai
University of Mumbai Fort|university of mumbai|mumbai university|convocation hall
Churchgate station|churchgate$|churchgate station
Western Railway Headquarters|western railways? head
Eros Cinema|\\beros\\b
Oval Maidan|oval maidan
Azad Maidan|azad maidan
Prince of Wales Museum (CSMVS)|vastu sangrahalaya|prince of wales
Jehangir Art Gallery|jehangir art
Regal Cinema|regal cinema
National Gallery of Modern Art|national gallery of modern
Asiatic Library Town Hall|asiatic (library|society)|town hall
Horniman Circle|horniman circle
Reserve Bank of India|reserve bank of india
Bombay Stock Exchange|stock exchange|phiroze jeejeebhoy
St Thomas Cathedral|st\\.? thomas.? cathedral
Old Customs House|old customs house
Mumbai Mint|\\bmint\\b
General Post Office|general post office|\\bgpo\\b
Ballard Estate Port Trust|port (trust|authority)
Elphinstone College|elphinstone college|एल्फिन्स्टन कॉलेज
David Sassoon Library|sassoon library
Army Navy Building|army.*navy build
Esplanade Mansion|esplanade mansion|watson
Kala Ghoda|kala ghoda
Leopold Cafe|leopold
Colaba Causeway Cusrow Baug|cusrow baug
Afghan Church|afghan church|john the evangelist
Sassoon Dock|sassoon dock
Radio Club|radio club
Mantralaya|mantralaya
Vidhan Bhavan|vidhan bha(v|w)an
Air India Building|air india
Trident Oberoi Nariman Point|\\btrident\\b|the oberoi
Express Towers|express tower
NCPA|ncpa|national cent(re|er) for (the )?performing
World Trade Centre Cuffe Parade|world trade cent
Wankhede Stadium|wankhede
Brabourne Stadium|brabourne
Marine Drive|marine drive
Taraporewala Aquarium|taraporewala
Girgaon Chowpatty|girgaon chowpatty|chowpatty beach|girgaum chowpatty
Metro INOX Cinema|metro (inox|cinema)|inox.*metro
Crawford Market|crawford market|phule (market|mandai)
Mumbai Police Headquarters|police headquarters|commissioner of police
JJ School of Art|j\\.? ?j\\.? school of art
Times of India Building|times of india
Cama Hospital|cama .*hospital
St Xavier's College|xavier.?s college
Jama Masjid|ja(m|mm)a masjid|juma masjid
Zaveri Bazaar Mumbadevi Temple|mumba ?devi
Mangaldas Market|mangaldas market
Minara Masjid|minara (masjid|mosque)
Royal Opera House|opera house
Mani Bhavan|mani bhavan
Babulnath Temple|babulnath
Walkeshwar Banganga|banganga
Hanging Gardens|hanging garden|pherozeshah mehta garden
Kamala Nehru Park|kamala nehru
Raj Bhavan|raj bha(v|w)an|governor
Antilia|antilia
Mahalaxmi Temple|mahala(x|ksh)mi (mandir|temple)
Haji Ali Dargah|haji ali (shah )?(bukhari )?dargah|^haji ali$
Mahalaxmi Racecourse|race ?course
Mahalaxmi Dhobi Ghat|dhobi ghat
Mumbai Central Station|mumbai central
Gloria Church Byculla|gloria church
Bhau Daji Lad Museum|bhau daji
Byculla Zoo Rani Baug|jijamata|rani baug
Magen David Synagogue|magen david
JJ Hospital|^(sir )?j\\.? ?j\\.? ?(group of )?hospitals?
Nehru Centre Planetarium|nehru (centre|planetarium)
Nehru Science Centre|nehru science
Atria Mall Worli|atria
World One Lodha|^world one
Worli Sea Face|worli sea ?face
Bandra-Worli Sea Link|sea link
Worli Fort|worli fort
Phoenix Palladium|palladium|phoenix mills|high street phoenix
Siddhivinayak Temple|siddhi ?vinayak (temple|mandir|ganapati)
Shivaji Park|shivaji park$|chhatrapati shivaji.*park|shivaji maharaj park
Shivaji Mandir Dadar|shivaji mandir
Chaityabhoomi|chaitya ?bh(oo|u)mi
Dadar station|^dadar( station)?$
Dadar Flower Market|flower market
Dadar TT Circle|khodadad circle|dadar t\\.?t
Mahim Dargah|mahim dargah|makhdoom
Mahim Church St Michael's|st\\.? michael
Mahim Fort|mahim fort
KEM Hospital|king edward memorial
Tata Memorial Hospital|tata memorial
Five Gardens|five gardens|manchershah joshi
Bandra station|^bandra( railway)?( station)?$
Mount Mary Church|mount mary|our lady of the mount
Bandra Fort|castella|bandra fort
Taj Lands End|lands end
Mannat Bandstand|bandstand
Jio World Drive BKC|jio world
Bharat Diamond Bourse|diamond bourse
National Stock Exchange|national stock exchange
Mumbai Airport T2|terminal 2|\\bt2\\b
Juhu Beach|juhu beach
ISKCON Juhu|iskcon
Prithvi Theatre|prithvi theatre
IIT Bombay Main Building|iit bombay|indian institute of technology
Powai Lake|powai lake
Film City|film city|dadasaheb phalke chitranagari
Kanheri Caves|kanheri
Global Vipassana Pagoda|vipassana pagoda'''.split('\n')
# rough spots (lat, lon) where a name alone matched something else: only matches within 600 m count, else the spot itself is used
NEAR={'BMC Headquarters':(18.9398,72.8346),'University of Mumbai Fort':(18.9290,72.8303),'Mumbai Mint':(18.9330,72.8385),'Air India Building':(18.9268,72.8206),'Ballard Estate Port Trust':(18.9375,72.8410),'Mumbai Police Headquarters':(18.9450,72.8335),'Zaveri Bazaar Mumbadevi Temple':(18.9503,72.8307),'Raj Bhavan':(18.9432,72.7925),'Taj Lands End':(19.0437,72.8190),'Mumbai Airport T2':(19.0975,72.8745),'Juhu Beach':(19.0980,72.8263),'IIT Bombay Main Building':(19.1334,72.9154),'Bharat Diamond Bourse':(19.0650,72.8640),'Mumbai Central Station':(18.9696,72.8194),'National Stock Exchange':(19.0601,72.8600),'Walkeshwar Banganga':(18.9455,72.7936),'Dadar station':(19.0186,72.8435),'Nehru Centre Planetarium':(18.9905,72.8145),'Metro INOX Cinema':(18.9434,72.8290),'Sassoon Dock':(18.9120,72.8262)}
from math import hypot,floor
def spot(a):
    x=(a[1]-72.842)*105250;y=(a[0]-19.1865)*110660;c=round(x/7732);r=round(y/4112);return f'{c}_{r}',x-c*7732,r*4112-y
H=os.path.dirname(os.path.abspath(__file__))+'/../work/sq/';D={k:{n:json.load(open(H+k+'/'+n+'.json')) for n in('buildings','places','land','base')} for k in S if os.path.isdir(H+k)};O=[];miss=[]
def cen(o):return sum(o[::2])/len(o[::2])/10,sum(o[1::2])/len(o[1::2])/10
# where a visitor should arrive, when the middle of the named building faces the wrong street
FRONT={'Chhatrapati Shivaji Maharaj Terminus':(-1088,-1480)}
for i,l in enumerate(L):
    n,*p=l.split('|');p=re.compile('|'.join(p),re.I);best=None;sp=spot(NEAR[n]) if n in NEAR else None
    ok=lambda x,z:not sp or hypot(x-sp[1],z-sp[2])<600
    for j,k in enumerate(D):
        if sp and k!=sp[0]:continue
        B=D[k]['buildings'];h=[a for a,b in enumerate(B) if isinstance(b[4],str) and p.search(b[4]) and ok(*cen(b[5]))]
        if h:
            a=max(h,key=lambda a:B[a][1]*len(B[a][5]));x,z=cen(B[a][5]);h=[q for q in h if abs(cen(B[q][5])[0]-x)+abs(cen(B[q][5])[1]-z)<250];best=(k,x,z,h,'building');break
    if not best:
        for k in D:
            if sp and k!=sp[0]:continue
            h=[q for q in D[k]['places'] if p.search(str(q[0])) and ok(q[2],q[3])]
            if h:
                h.sort(key=lambda q:len(q[0]));q=h[0];best=(k,q[2],q[3],[],'listing: '+q[0]);break
    if not best and sp:best=(*sp,[],'known spot')
    if n in FRONT and best:best=(best[0],*FRONT[n],*best[3:])
    if best:O.append([i+1,n,best[0],round(best[1]),round(best[2]),best[3],best[4]])
    else:miss.append(n)
json.dump(O,open(os.path.dirname(os.path.abspath(__file__))+'/places100.json','w'),ensure_ascii=False,indent=0)
print(len(L),'wanted',len(O),'found; not found:',miss);
for o in O:
    if o[1] in NEAR:print(o[0],o[1],o[2],o[3],o[4],len(o[5]),o[6][:60])
