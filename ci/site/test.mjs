// node ci/site/test.mjs: shut countries get 451, all others and unknown ones get the page
import w from './_worker.js';
const env = { ASSETS: { fetch: async () => new Response('page') } };
const at = async c => { const r = new Request('https://x.test/'); if (c !== undefined) Object.defineProperty(r, 'cf', { value: { country: c } }); return (await w.fetch(r, env)).status; };
const want = { PK: 451, CN: 451, IN: 200, US: 200, NP: 200, BD: 200, HK: 200, T1: 200, XX: 200 };
let bad = 0;
for (const [c, s] of Object.entries(want)) if ((await at(c)) !== s) { bad++; console.log('wrong for', c); }
if ((await at()) !== 200) { bad++; console.log('wrong without a country'); }
console.log(bad ? 'FAILED' : 'country check ok'); process.exit(bad ? 1 : 0);
