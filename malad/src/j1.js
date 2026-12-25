// re-drive one jam spot: node j1.js x z
const fs=require('fs');let s=fs.readFileSync(__dirname+'/jam.js','utf8');s=s.replace("i%parts==part)",`Math.hypot((e.r.p[0]+e.r.p.at(-3))/2-(${process.argv[2]}),(e.r.p[2]+e.r.p.at(-1))/2-(${process.argv[3]}))<90)`);process.argv[2]='dyn';process.argv[3]='0';process.argv[4]='99';module.paths=require.main.paths;eval(s)
