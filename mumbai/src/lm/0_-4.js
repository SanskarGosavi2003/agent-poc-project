/* Bandra-Worli Sea Link. Place of the Bandra tower: the point Wikipedia gives for the bridge, which falls on the mapped carriageways. Published figures (T.Y. Lin): tower 128 m, two 250 m spans, four planes of stays; Worli towers about 55 m, 150 m spans. How the legs join, and the exact place of the Worli towers, are from general knowledge: not surveyed. Deck at 17 m (seadecks.py) */
name('Bandra-Worli Sea Link');
{const f=FR(-2819.5,159,-.255),C='#d6d2c6',D='#bdb8ab',K='#e4e2da',DY=17.2;
 for(const s of[-1,1]){const q=(a,b,R,c=C)=>f.rod([s*a[0],a[1],a[2]],[s*b[0],b[1],b[2]],R,c,'beam');
  // feet, flaring outwards from the pile cap to the deck, then leaning in to the head
  f.put('box',s*12.3,-3,0,30,6.5,24,'#8f8a7e');
  q([15.5,2,0],[21.6,DY,0],2.5);q([9,2,0],[3.3,DY,0],2.5);q([21.6,DY-1,0],[13.6,82,0],2);q([3.3,DY-1,0],[9.6,82,0],1.9);
  f.put('box',s*12.3,DY-4.2,0,22,2.6,4.4,D);f.put('box',s*11.8,60,0,9.5,2.2,3.4,D);f.put('box',s*11.6,80,0,7.6,46,4.6,C);f.put('box',s*11.6,126,0,5.2,2.2,3.4,D);
  // the stays: two planes to a carriageway, one on each edge of the deck
  for(const e of[5.1,19.4])for(const w of[-1,1])for(let i=0;i<33;i++){const v=18+i*7;f.rod([s*e,DY+.6,w*v],[s*(11.6+(e>10?2.6:-2.6)),84+i*1.24,w*1.8],.13,K)}
  // edge beams of the cable-stayed part
  for(const e of[5.1,19.4])f.put('box',s*e,DY-1.6,0,.7,2.3,500,D)}
 f.put('box',0,95,0,16,2.4,3,D);f.put('box',0,118,0,16,2.4,3,D)}
{const f=FR(-3110,1262,-.255),C='#d6d2c6',D='#bdb8ab',K='#e4e2da',DY=17.2;
 for(const s of[-1,1]){const q=(a,b,R,c=C)=>f.rod([s*a[0],a[1],a[2]],[s*b[0],b[1],b[2]],R,c,'beam');
  f.put('box',s*12.3,-3,0,28,6,16,'#8f8a7e');q([15.5,1,0],[20.6,DY,0],1.5);q([9,1,0],[4,DY,0],1.5);q([20.6,DY-1,0],[14,42,0],1.25);q([4,DY-1,0],[10.6,42,0],1.25);f.put('box',s*12.3,DY-3.4,0,20,2,3,D);f.put('box',s*12.3,41,0,5.6,16,3.2,C);
  for(const e of[5.1,19.4])for(const w of[-1,1])for(let i=0;i<20;i++)f.rod([s*e,DY+.6,w*(14+i*6.6)],[s*(12.3+(e>10?2:-2)),42.5+i*.68,w*1.3],.11,K);
  for(const e of[5.1,19.4])f.put('box',s*e,DY-1.6,0,.7,2.3,300,D)}}
