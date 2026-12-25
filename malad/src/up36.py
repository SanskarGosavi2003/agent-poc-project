# Mumbai autos: black hood and body, yellow only at the waist and round the windscreen (street photos)
s=open('app.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
r("if((P.getY(i)-b.min.y)/h<.56&&r>g&&g>B*1.7&&r>.12)","const hy=(P.getY(i)-b.min.y)/h,hz=(P.getZ(i)-b.min.z)/(b.max.z-b.min.z);if(!(hy>.3&&hy<.52||hz>.72&&hy>.3&&hy<.86)&&r>g&&g>B*1.7&&r>.12)")
open('app.html','w').write(s)
