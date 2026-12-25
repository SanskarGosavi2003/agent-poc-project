import json,sys,subprocess,os,concurrent.futures as cf
def grab(ids):
    ids=[i for i in ids if not os.path.exists(f'im/{i}.jpg')];U={}
    def b(c):
        r=subprocess.run(['curl','-s','-m','40','https://graph.mapillary.com/?ids='+','.join(c)+'&fields=id,thumb_2048_url'],capture_output=True,text=True).stdout
        try:return {k:v['thumb_2048_url'] for k,v in json.loads(r).items() if 'thumb_2048_url' in v}
        except Exception as e:return {}
    with cf.ThreadPoolExecutor(8) as x:
        for u in x.map(b,[ids[i:i+50] for i in range(0,len(ids),50)]):U.update(u)
        list(x.map(lambda q:subprocess.run(['curl','-s','-m','40','-o',f'im/{q[0]}.jpg',q[1]]),U.items()))
    return len(ids),len(U)
if __name__=='__main__':
    tag,a,b=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]);M=json.load(open(f'meta_{tag}.json'));P={o[0]:o for o in json.load(open('pts.json'))}
    print(grab([i for i in M if i in P and a<=P[i][2]<=b and (len(sys.argv)<5 or P[i][6] in sys.argv[4:])]))
