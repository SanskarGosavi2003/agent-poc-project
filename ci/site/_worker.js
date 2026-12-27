// The page is not served in countries that India is in an armed or armed border conflict with. Runs only for the pages named in _routes.json; everything else goes out as plain files.
const SHUT = new Set(['PK', 'CN']);
export default {
  async fetch(request, env) {
    if (SHUT.has(request.cf?.country)) {
      return new Response('<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Not available</title><p style="font:16px/1.5 system-ui;margin:20vh auto;max-width:24em;padding:0 1em">This site is not available in your country.</p>', {
        status: 451,
        headers: { 'content-type': 'text/html; charset=utf-8', 'cache-control': 'no-store', 'x-content-type-options': 'nosniff' },
      });
    }
    return env.ASSETS.fetch(request);
  },
};
