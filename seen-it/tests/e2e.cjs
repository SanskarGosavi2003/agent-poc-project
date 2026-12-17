// End-to-end tests for Seen it. Run: node seen-it/tests/e2e.js [path/to/jszip.min.js]
// Stubs Claude's page runtime (db, user, sample) in memory so every feature runs in a real browser.
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const PAGE = 'file://' + path.resolve(__dirname, '../index.html');
const JSZIP = process.argv[2];
const OUT = process.env.SHOTS || path.resolve(__dirname, 'shots');
fs.mkdirSync(OUT, { recursive: true });

let failed = 0, passed = 0;
const ok = (cond, name, extra = '') => { if (cond) { passed++; console.log('  ✓', name); } else { failed++; console.log('  ✗', name, extra); } };

function mock(state) {
  window.__store = state.docs;
  const listeners = [];
  const clone = d => JSON.parse(JSON.stringify(d));
  const snapDoc = p => { const d = __store[p]; return { id: p.split('/').pop(), exists: !!d, data: () => d && clone(d), metadata: { fromCache: false, hasPendingWrites: false } }; };
  const colDocs = cp => Object.keys(__store).filter(p => p.startsWith(cp + '/') && p.split('/').length === cp.split('/').length + 1).sort().map(snapDoc);
  const notify = () => listeners.forEach(l => l());
  const db = {
    doc: p => ({ path: p, get: async () => snapDoc(p),
      set: async d => { __store[p] = clone(d); window.__writes = (window.__writes || 0) + 1; setTimeout(notify); },
      delete: async () => { delete __store[p]; setTimeout(notify); },
      onSnapshot(n) { const f = () => n(snapDoc(p)); listeners.push(f); setTimeout(f); return () => {}; } }),
    collection: cp => ({ path: cp, get: async () => ({ docs: colDocs(cp), metadata: { fromCache: false } }),
      onSnapshot(n) { const f = () => { const docs = colDocs(cp); n({ docs, size: docs.length, empty: !docs.length, metadata: { fromCache: false, hasPendingWrites: false }, docChanges: () => [] }); }; listeners.push(f); setTimeout(f, 50); return () => {}; } }),
  };
  const user = { id: async () => state.uid, me: async () => ({ id: state.uid, name: 'Test Viewer' }),
    profiles: async ids => Object.fromEntries(ids.map(i => [i, { id: i, name: i === 'friend' ? 'Friend One' : '' }])), isOwner: async () => true };
  const json = async prompt => {
    window.__prompts = (window.__prompts || []).concat(prompt.slice(0, 60));
    if (prompt.includes('typed')) return [{ t: 'Kaagaz Ke Phool', y: 1959, d: 'Guru Dutt', c: 'India', g: ['Drama'] }];
    if (prompt.includes('Recommend')) return [{ t: 'Tampopo', y: 1985, d: 'Juzo Itami', c: 'Japan', g: ['Comedy'], why: 'Shares the food-loving warmth of films you rated 9.' }];
    if (prompt.includes('For each film')) return prompt.split('\n').slice(1).map((l, i) => ({ i, d: 'Someone', c: 'USA', g: ['Drama'] }));
    return Array.from({ length: 25 }, (_, i) => ({ t: 'Pulled Film ' + i + ' ' + Math.random().toString(36).slice(2, 6), y: 2000 + i, d: 'D', c: 'Peru', g: ['Drama'] }));
  };
  const sample = Object.assign(async () => ({ text: '' }), { json });
  window.claude = { use: async n => ({ db, user, sample })[n] ?? null };
}

async function open(browser, state, { width = 1280, height = 900, hash = '' } = {}) {
  const ctx = await browser.newContext({ viewport: { width, height } });
  await ctx.grantPermissions(['clipboard-read', 'clipboard-write']);
  const p = await ctx.newPage();
  p.errors = [];
  p.on('pageerror', e => p.errors.push(e.message));
  await p.route(/fonts\.(googleapis|gstatic)\.com/, r => r.fulfill({ status: 200, body: '' }));
  await p.route(/cdnjs\.cloudflare\.com/, r => JSZIP ? r.fulfill({ path: JSZIP, contentType: 'application/javascript' }) : r.abort());
  if (state) await p.addInitScript(mock, state);
  await p.goto(PAGE + hash);
  await p.waitForTimeout(400);
  return p;
}
const store = p => p.evaluate(() => window.__store);
const recsIn = s => Object.entries(s).filter(([k]) => /^data\/users\/u1\/b\d+$/.test(k)).flatMap(([, v]) => Object.values(v.m));
const noOverflow = p => p.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1);

(async () => {
  const browser = await chromium.launch();
  const posterFile = fs.readdirSync(path.resolve(__dirname, '../../seen-it/posters_out')).filter(f => f.endsWith('.json') && !f.startsWith('_'));
  const posters = Object.fromEntries(posterFile.slice(0, 400).map(f => ['posters/' + f.replace('.json', ''), JSON.parse(fs.readFileSync(path.resolve(__dirname, '../posters_out', f)))]));
  const friendList = { id: 'lfriend1', name: 'Rainy day comfort films', note: 'For when it pours.', ranked: true, films: [{ id: 'the-godfather-1972', t: 'The Godfather', y: 1972, d: 'Francis Ford Coppola' }, { id: 'amelie-2001', t: 'Amélie', y: 2001, d: 'Jean-Pierre Jeunet' }] };
  const state = { uid: 'u1', docs: { ...posters, 'lists/friend': { lists: [friendList] } } };

  console.log('1. Rating deck saves to the database');
  let p = await open(browser, state);
  ok(await p.isVisible('.ticket'), 'card shows');
  for (let i = 0; i < 12; i++) { await p.keyboard.press('s'); await p.keyboard.press(String((i % 9) + 1)); }
  await p.keyboard.press('n'); await p.keyboard.press('w'); await p.keyboard.press('x');
  await p.waitForTimeout(1800);
  let s = await store(p);
  let recs = recsIn(s);
  ok(recs.filter(r => r.s === 'seen').length === 12, '12 ratings in db', recs.length);
  ok(recs.some(r => r.s === 'want') && recs.some(r => r.s === 'no') && recs.some(r => r.s === 'skip'), 'not seen / watchlist / never heard stored');
  ok((await p.textContent('#today')) === '15', 'today counter = 15', await p.textContent('#today'));
  ok((await p.textContent('#sync')).includes('Synced'), 'sync label says synced');
  await p.keyboard.press('u'); await p.waitForTimeout(1200);
  ok((await p.textContent('#today')) === '14', 'undo removes last answer');
  await p.screenshot({ path: OUT + '/rate.png' });

  console.log('2. Posters load from the database, missing ones get requested');
  await p.evaluate(() => location.hash = 'films'); await p.waitForTimeout(1500);
  const imgs = await p.$$eval('#fgrid .po img', a => a.length);
  ok(imgs > 0, `posters render in Films grid (${imgs})`);
  await p.fill('#fq', 'zzz-no-such'); await p.waitForTimeout(200);
  ok(await p.isVisible('#fcl'), 'offers Find with Claude for unknown film');
  await p.click('#fcl'); await p.waitForTimeout(500);
  ok((await p.textContent('#fcres')).includes('Kaagaz Ke Phool'), 'Claude search result shows');
  await p.fill('#fq', ''); await p.waitForTimeout(3500);
  s = await store(p);
  ok(Array.isArray(s['posterq/u1']?.want) && s['posterq/u1'].want.some(w => w.id === 'kaagaz-ke-phool-1959'), 'film without poster is queued in posterq');
  await p.screenshot({ path: OUT + '/films.png' });

  console.log('3. Film page: rate, status, lists');
  await p.click('#fgrid .pc >> nth=0'); await p.waitForTimeout(300);
  ok(await p.isVisible('#sheet'), 'film sheet opens');
  const fidOpen = await p.getAttribute('#sheet .po', 'data-pid');
  await p.click('[data-sr="9"]'); await p.waitForTimeout(1200);
  ok(recsIn(await store(p)).some(r => r.f.id === fidOpen && r.r === 9), 'rating from sheet saved');
  await p.screenshot({ path: OUT + '/sheet.png' });
  await p.click('#sh-new'); await p.waitForTimeout(500);
  ok((await p.evaluate(() => location.hash)).startsWith('#l-'), 'start-a-list goes to new list page');
  await p.fill('#lname', 'My best of all time'); await p.fill('#lnote', 'No order.');
  await p.fill('#ladd', 'Parasite'); await p.waitForTimeout(200);
  await p.click('#ldrop [data-add]'); await p.waitForTimeout(300);
  await p.click('#ledit'); await p.waitForTimeout(1200);
  s = await store(p);
  const mine = s['lists/u1']?.lists?.[0];
  ok(mine?.name === 'My best of all time' && mine.films.length === 2, 'list saved to db with 2 films', JSON.stringify(mine)?.slice(0, 120));
  await p.click('#lshare'); await p.waitForTimeout(200);
  const clip = await p.evaluate(() => navigator.clipboard.readText());
  ok(clip === 'https://claude.ai/artifact/KzYAzUQKVtzipNJzAtyb4V#l-' + mine.id, 'Share copies the list link', clip);
  await p.screenshot({ path: OUT + '/list.png' });

  console.log('4. Friends\' lists');
  await p.evaluate(() => location.hash = 'lists'); await p.waitForTimeout(600);
  const othersTxt = await p.textContent('#lothers');
  ok(othersTxt.includes('Rainy day comfort films') && othersTxt.includes('Friend One'), 'friend list shown with owner name');
  await p.screenshot({ path: OUT + '/lists.png' });
  await p.click('#lothers .lc'); await p.waitForTimeout(400);
  ok((await p.textContent('#lpage')).includes('List by Friend One'), 'friend list page opens');
  await p.click('#lclone'); await p.waitForTimeout(1200);
  ok((await store(p))['lists/u1'].lists.some(l => l.name === 'Rainy day comfort films'), 'Save a copy adds it to my lists');
  ok(p.errors.length === 0, 'no page errors so far', p.errors.join(' | '));
  const finalState = { uid: 'u1', docs: await store(p) };
  await p.context().close();

  console.log('5. A fresh device restores everything; deep links work');
  p = await open(browser, finalState, { hash: '#l-lfriend1' });
  await p.waitForTimeout(600);
  ok((await p.textContent('#lpage')).includes('Rainy day comfort films'), 'list deep link opens');
  await p.evaluate(() => location.hash = 'rate'); await p.waitForTimeout(400);
  ok((await p.textContent('#st-seen')) === '12', 'ratings restored from db on new device', await p.textContent('#st-seen'));
  await p.evaluate(() => location.hash = 'f-parasite-2019'); await p.waitForTimeout(400);
  ok(await p.isVisible('#sheet') && (await p.textContent('#sh-t')) === 'Parasite', 'film deep link opens film page');
  await p.keyboard.press('Escape');

  console.log('6. Profile and taste');
  await p.evaluate(() => location.hash = 'profile'); await p.waitForTimeout(500);
  ok((await p.textContent('#pname')) === 'Test Viewer', 'profile shows viewer name');
  ok((await p.$$eval('#pfav .pc', a => a.length)) === 4, 'top-rated four shown');
  ok((await p.$$eval('#dgrid .pc', a => a.length)) >= 12, 'diary grid lists seen films');
  await p.screenshot({ path: OUT + '/profile.png' });
  await p.click('.tabs [data-t=taste]'); await p.waitForTimeout(300);
  ok((await p.textContent('#p-taste')).includes('Genres'), 'taste tab renders');
  await p.screenshot({ path: OUT + '/taste.png', fullPage: true });

  console.log('7. Claude picks');
  await p.evaluate(() => location.hash = 'picks'); await p.waitForTimeout(300);
  ok((await p.$$eval('#picks .pc', a => a.length)) > 10, 'match grid shows');
  await p.click('#askc'); await p.waitForTimeout(600);
  ok((await p.textContent('#cpicks')).includes('Tampopo'), 'Claude pick appears');
  await p.click('#cpicks .pc'); await p.waitForTimeout(300);
  ok((await p.textContent('#sheet')).includes('food-loving'), 'pick shows why');
  await p.keyboard.press('Escape');
  ok(p.errors.length === 0, 'no page errors', p.errors.join(' | '));
  await p.context().close();

  console.log('8. Deck refills from Claude when it runs low');
  {
    const q = await open(browser, { uid: 'u1', docs: {} });
    // answer everything but 5 films quickly through the page's own functions
    await q.evaluate(() => { for (let i = 0; i < 400; i++) { document.body.dispatchEvent(new KeyboardEvent('keydown', { key: 'x', bubbles: true })); if (document.querySelector('.empty')) break; } });
    await q.waitForTimeout(1500);
    const note = await q.textContent('#poolnote');
    ok(/\d+ films queued/.test(note) && parseInt(note) > 0, 'deck refilled with Claude films (' + note.slice(0, 30) + ')');
    ok((await q.evaluate(() => window.__prompts || [])).some(x => x.includes('rating app')), 'pull request sent to Claude');
    ok(q.errors.length === 0, 'no page errors', q.errors.join(' | '));
    await q.context().close();
  }

  console.log('9. Letterboxd import');
  if (JSZIP) {
    const JSZipNode = require(JSZIP.replace(/dist\/jszip\.min\.js$/, ''));
    const z = new JSZipNode();
    z.file('ratings.csv', 'Date,Name,Year,Letterboxd URI,Rating\n2024-01-02,Parasite,2019,https://boxd.it/a,4.5\n2024-02-03,"Kaagaz Ke Phool",1959,https://boxd.it/b,5\n2024-03-04,"Crazy, Stupid, Love.",2011,https://boxd.it/c,3\n');
    z.file('watched.csv', 'Date,Name,Year,Letterboxd URI\n2024-01-02,Parasite,2019,https://boxd.it/a\n2023-05-05,Heat,1995,https://boxd.it/d\n');
    z.file('watchlist.csv', 'Date,Name,Year,Letterboxd URI\n2024-06-01,Tampopo,1985,https://boxd.it/e\n');
    z.file('lists/best-of.csv', 'Letterboxd list export v7\nDate,Name,Tags,URL,Description\n2024-01-01,Best of,,https://boxd.it/l,My favourites\n\nPosition,Name,Year,URL,Description\n1,Parasite,2019,https://boxd.it/a,\n2,Heat,1995,https://boxd.it/d,\n');
    const zp = path.join(OUT, 'letterboxd-test.zip');
    fs.writeFileSync(zp, await z.generateAsync({ type: 'nodebuffer' }));
    const q = await open(browser, { uid: 'u1', docs: {} }, { hash: '#import' });
    await q.setInputFiles('#file', zp); await q.waitForTimeout(1500);
    const res = await q.textContent('#impres');
    ok(res.includes('5 films') && res.includes('1 lists'), 'import summary: ' + res);
    const r2 = recsIn(await store(q));
    ok(r2.find(r => r.f.id === 'parasite-2019')?.r === 9, '4.5 stars became 9/10');
    ok(r2.find(r => r.f.id === 'crazy-stupid-love-2011')?.r === 6, 'quoted titles with commas parsed');
    ok(r2.find(r => r.f.id === 'tampopo-1985')?.s === 'want', 'watchlist imported');
    ok((await store(q))['lists/u1']?.lists?.[0]?.films?.length === 2, 'Letterboxd list imported');
    ok(await q.isVisible('#enrichbox'), 'offers to fill in details');
    await q.click('#enrich'); await q.waitForTimeout(1500);
    ok(recsIn(await store(q)).find(r => r.f.id === 'tampopo-1985')?.f.g?.length > 0, 'details filled in by Claude');
    ok(q.errors.length === 0, 'no page errors', q.errors.join(' | '));
    await q.context().close();
  } else console.log('  (skipped: pass path to jszip.min.js)');

  console.log('10. Works without Claude runtime (local only) and on phones');
  p = await open(browser, null, { width: 390, height: 844 });
  for (let i = 0; i < 6; i++) { await p.keyboard.press('s'); await p.keyboard.press('7'); }
  for (const v of ['rate', 'films', 'picks', 'lists', 'profile', 'import']) {
    await p.evaluate(v => location.hash = v, v); await p.waitForTimeout(250);
    ok(await noOverflow(p), `no sideways scroll on phone: ${v}`);
    if (v === 'rate' || v === 'lists') await p.screenshot({ path: OUT + `/phone-${v}.png` });
  }
  ok((await p.textContent('#sync')).includes('device'), 'falls back to this-device storage');
  ok(p.errors.length === 0, 'no page errors', p.errors.join(' | '));
  await browser.close();
  console.log(`\n${passed} passed, ${failed} failed`);
  process.exit(failed ? 1 : 0);
})();
