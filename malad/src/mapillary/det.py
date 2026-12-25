# det.py tag part parts : text boxes + readings per photo -> ocr2/<id>.json
import sys,json,os,cv2,numpy as np;cv2.setNumThreads(1)
from rapidocr_onnxruntime import RapidOCR
tag,a,n=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);e=RapidOCR(intra_op_num_threads=1,det_model_path=None,det_limit_side_len=1408,det_limit_type='max',det_box_thresh=.45,text_score=.0)
e.text_detector.postprocess_op.box_thresh=.45
P={o[0]:o for o in json.load(open('pts.json'))}
ALL=json.load(open(f'meta_{tag}.json'));keep=[];last={}
for i in sorted((i for i in ALL if i in P),key=lambda i:(P[i][6],ALL[i]['captured_at'])):
    s,x,z=P[i][6],P[i][1],P[i][2]
    if s in last and np.hypot(x-last[s][0],z-last[s][1])<2.2:continue
    last[s]=(x,z);keep.append(i)
if a==0:print('photos to read',len(keep),flush=True)
import time;T=time.time();L=float(sys.argv[4]) if len(sys.argv)>4 else 1e9
for i in keep[a::n]:
    if time.time()-T>L:break
    f=f'ocr2/{i}.json'
    if os.path.exists(f) or not os.path.exists(f'im/{i}.jpg'):continue
    im=cv2.imread(f'im/{i}.jpg')
    if im is None:continue
    s=1408/max(im.shape[:2]);sm=cv2.resize(im,None,fx=s,fy=s,interpolation=cv2.INTER_AREA) if s<1 else im;s=min(s,1)
    d=e.text_detector(sm)[0];r=[] if d is None else [[(np.array(q)/s).tolist(),'',0] for q in d]
    h,w=im.shape[:2];json.dump([[[[round(float(p[0])/w,5),round(float(p[1])/h,5)] for p in q[0]],q[1],round(float(q[2]),2)] for q in r or []],open(f,'w'))
