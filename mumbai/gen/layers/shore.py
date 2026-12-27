"""shore: trees that the area's data has standing out in the sea or a creek go. Mangroves are kept: those are 'plants', not trees."""
import json,numpy as np,shapely
import core
def make(A):
    T=json.load(open(f'{core.S}{A.k}.json'))['trees.json'];W=[g for g in A.wt.geometries];d=[]
    if W and T:
        U=shapely.union_all(W).buffer(-2);shapely.prepare(U);a=np.array([v[:2] for v in T],float)/10;d=np.nonzero(shapely.contains_xy(U,a[:,0],a[:,1]))[0].tolist()
    return {'set':{},'items':[],'drop':d,'skip':{},'src':len(d)}
