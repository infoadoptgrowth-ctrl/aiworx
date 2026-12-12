// Tells Bing (and other IndexNow engines) which pages changed. ChatGPT search relies largely on Bing's index.
// Run after publishing:  node scripts/indexnow.mjs            (all URLs in sitemap.xml)
//                        node scripts/indexnow.mjs /blog /about (only these paths)
import { readFileSync } from 'node:fs';
const HOST = 'aiworxllc.com';
const KEY = 'f08c7a35df7e63295f45f3cd5476d775'; // served at https://aiworxllc.com/f08c7a35df7e63295f45f3cd5476d775.txt
const root = new URL('..', import.meta.url);
const args = process.argv.slice(2);
const urls = args.length
  ? args.map((p) => `https://${HOST}${p.startsWith('/') ? p : '/' + p}`)
  : [...readFileSync(new URL('sitemap.xml', root), 'utf8').matchAll(/<loc>([^<]+)<\/loc>/g)].map((m) => m[1]);
const res = await fetch('https://api.indexnow.org/indexnow', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json; charset=utf-8' },
  body: JSON.stringify({ host: HOST, key: KEY, keyLocation: `https://${HOST}/${KEY}.txt`, urlList: urls }),
});
console.log(`IndexNow: ${res.status} ${res.statusText} for ${urls.length} URLs`);
