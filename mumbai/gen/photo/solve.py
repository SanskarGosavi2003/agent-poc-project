"""solve.py place out: open photos of a place -> where every camera stood and thousands of measured points on the building. Plain geometry (SIFT corners, matching, bundle adjustment), no AI, one thread of chance fixed.
Photos: Wikimedia Commons, only licences that allow building from them; every author is written to credits.json. One request at a time, and a wait whenever the server asks for one."""
import json,os,re,sys,time,urllib.request,urllib.parse,urllib.error,numpy as np
H=os.path.dirname(os.path.abspath(__file__));K,O=sys.argv[1:3];PL=json.load(open(H+'/places.json')).get(K) or {'name':K,'cats':[]};I=O+'/img';os.makedirs(I,exist_ok=True);T0=time.time();LEFT=lambda:float(os.environ.get('FETCH_S','2400'))-(time.time()-T0)
OK=re.compile(r'^(CC BY(-SA)? \d|CC0|Public domain|CC-BY(-SA)?-\d)',re.I);NOT=re.compile(r'night|illuminat|interior|inside|map|plan|stamp|paint|drawing|postcard|1[89]\d\d|statue|people|logo|panorama',re.I)
def raw(u):
    for k in range(8):
        try:return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'open-city-model/1.0 (3D city from open data)'}),timeout=60).read()
        except urllib.error.HTTPError as e:
            if e.code not in(429,503) or k==7 or LEFT()<0:raise
            time.sleep(min(120,int(e.headers.get('Retry-After') or 5*2**k)+1))
api=lambda **q:json.loads(raw('https://commons.wikimedia.org/w/api.php?format=json&action=query&'+urllib.parse.urlencode(q)))
F={}
for c in PL['cats']:
    m={}
    for _ in range(20):
        d=api(generator='categorymembers',gcmtype='file',gcmlimit=50,gcmtitle='Category:'+c,prop='imageinfo',iiprop='url|size|extmetadata|mime',iiurlwidth=1600,iiextmetadatafilter='LicenseShortName|Artist',**m)
        for p in d.get('query',{}).get('pages',{}).values():
            if 'imageinfo' in p:
                i=p['imageinfo'][0];x=i.get('extmetadata',{});F[p['title']]={'url':i.get('thumburl'),'w':i['width'],'h':i['height'],'mime':i['mime'],'licence':x.get('LicenseShortName',{}).get('value',''),'by':re.sub('<[^>]+>','',x.get('Artist',{}).get('value','')).strip()[:90],'page':i['descriptionurl']}
        m=d.get('continue')
        if not m:break
        time.sleep(1)
    print(c,'->',len(F),'files so far',flush=True)
use={k:v for k,v in sorted(F.items()) if v['mime']=='image/jpeg' and min(v['w'],v['h'])>=900 and OK.match(v['licence']) and not NOT.search(k)};print('usable by licence and size',len(use),flush=True);got={}
for k,v in list(use.items())[:220]:
    f=re.sub(r'[^A-Za-z0-9]+','_',k[5:])[:70]+'.jpg'
    if LEFT()<0:print('time for fetching is up');break
    try:
        if not os.path.exists(f'{I}/{f}'):open(f'{I}/{f}','wb').write(raw(v['url']));time.sleep(1)
        got[f]=v
    except Exception as e:print('left out',k[:50],repr(e)[:70])
if not PL['cats']:got={f:{} for f in sorted(os.listdir(I))}          # photos already lie in out/img (for trying it out)
json.dump(got,open(O+'/credits.json','w'),ensure_ascii=False,indent=0);print('photos',len(got),round(time.time()-T0),'s',flush=True)
R={'place':PL['name'],'files':len(F),'usable':len(use),'photos':len(got)}
if len(got)>=8:
    import pycolmap as pc
    from pathlib import Path
    pc.set_random_seed(0);db=Path(O)/'db.db';t=time.time();e=pc.FeatureExtractionOptions();e.max_image_size=1600;e.sift.max_num_features=6000
    pc.extract_features(db,I,camera_mode=pc.CameraMode.PER_IMAGE,extraction_options=e,device=pc.Device.cpu);print('corners',round(time.time()-t),'s',flush=True)
    pc.match_exhaustive(db,device=pc.Device.cpu);print('matched',round(time.time()-t),'s',flush=True)
    M=pc.incremental_mapping(db,I,Path(O)/'sparse');print('solved',round(time.time()-t),'s',{i:(m.num_reg_images(),m.num_points3D()) for i,m in M.items()},flush=True)
    if M:
        m=max(M.values(),key=lambda m:m.num_reg_images());P=np.array([p.xyz for p in m.points3D.values() if p.track.length()>=3 and p.error<2]);C=np.array([p.color for p in m.points3D.values() if p.track.length()>=3 and p.error<2]);cam=[im for im in m.images.values() if im.has_pose];G=np.array([im.cam_from_world().rotation.matrix() for im in cam])
        if len(P)<200:R.update(placed=m.num_reg_images(),points=len(P),why='too few points seen in three photos');json.dump(R,open(O+'/report.json','w'),indent=1);print(R);sys.exit()
        up=-np.median(G[:,1],0);up/=np.linalg.norm(up);a=np.median(G[:,2],0);a-=up*(a@up);a/=np.linalg.norm(a);b=np.cross(up,a);X=(P-np.median(P,0))@np.array([b,up,a]).T      # people hold cameras upright: that gives the vertical
        s=np.percentile(np.abs(X-np.median(X,0)),75,0).max();keep=(np.abs(X)<6*s).all(1);X,C=X[keep],C[keep];np.savez_compressed(O+'/points.npz',x=X.astype('f4'),c=C);R.update(placed=m.num_reg_images(),points=len(X),error_px=round(m.compute_mean_reprojection_error(),2),models=len(M))
        from PIL import Image,ImageDraw
        W=Image.new('RGB',(1800,700),'#ffffff');d=np.asarray(W).copy();lo,hi=np.percentile(X,1,0),np.percentile(X,99,0);sc=560/max((hi-lo)[:2].max(),(hi-lo)[2])
        for n,(i,j) in enumerate(((0,1),(2,1),(0,2))):
            u=((X[:,i]-(lo+hi)[i]/2)*sc+300+600*n).astype(int);v=(350-(X[:,j]-(lo+hi)[j]/2)*sc).astype(int);q=(u>600*n)&(u<600*n+598)&(v>0)&(v<698)
            for du in(0,1):
                for dv in(0,1):d[v[q]+dv,u[q]+du]=C[q]
        Image.fromarray(d).save(O+'/points.png')
json.dump(R,open(O+'/report.json','w'),indent=1);print(R)
