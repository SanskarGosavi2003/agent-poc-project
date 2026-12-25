# cred.py : credit every photographer whose photo is on a shop board (CC BY-SA 4.0), from ../mly/used.json
import json,glob,os,collections
O='/home/user/agent-poc-project/malad/';M='../mly/';U=set(json.load(open(M+'used.json')))|set(json.load(open(M+'extra_used.json')));C=collections.defaultdict(list)
for f in glob.glob(M+'meta_*.json'):
    for i,m in json.load(open(f)).items():
        if i in U:C[(m.get('creator') or {}).get('username','unknown')].append(i);U.discard(i)
H='\n== Shop board photos ==\n';t=open(O+'credits.txt').read().split(H)[0].rstrip()+'\n'
t+=H+'Cropped, straightened and brightened from street photos on Mapillary (mapillary.com), CC BY-SA 4.0,\nhttps://creativecommons.org/licenses/by-sa/4.0/ . The edited crops (boards*.webp) are shared under the same licence.\n'
for n,l in sorted(C.items(),key=lambda c:-len(c[1])):t+=f'\n{n}, {len(l)} photos:\n'+' '.join('https://www.mapillary.com/app/?pKey='+i for i in sorted(l))+'\n'
open(O+'credits.txt','w').write(t);print({k:len(v) for k,v in C.items()},'without source:',len(U))
